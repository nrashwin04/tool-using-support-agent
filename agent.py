import json

from openai import OpenAI
from support_tools import get_ticket,search_documents


client = OpenAI()

get_ticket_tool = {
    "type": "function",
    "name": "get_ticket",
    "description": "Look up a Northstar support ticket using its ticket ID.",
    "parameters": {
        "type": "object",
        "properties": {
            "ticket_id": {
                "type": "string",
                "description": "The ticket ID, such as TIC-001.",
            }
        },
        "required": ["ticket_id"],
        "additionalProperties": False,
    },
    "strict": True,
}

ticket_id = input(
    "Ticket ID (TIC-001, TIC-002, or TIC-003): "
).strip()

input_list = [
    {
        "role": "user",
        "content": f"Look up ticket {ticket_id} and draft a support reply using its details.",
    }
]

response = client.responses.create(
    model="gpt-6.2-astra",
    input=input_list,
    tools=[get_ticket_tool],
    tool_choice={"type": "function", "name": "get_ticket"},
)

tool_call = next(
    (item for item in response.output if item.type == "function_call"),
    None,
)

if tool_call is None:
    print("The model did not request the ticket tool.")
else:
    input_list.extend(response.output)

    arguments = json.loads(tool_call.arguments)
    ticket = get_ticket(arguments["ticket_id"])

    if ticket is None:
        evidence = {"error": "Ticket was not found."}
    else:
        question = ticket["cust_question"].lower()
        all_documents = search_documents(ticket["cust_question"], limit=10)

        if any(term in question for term in ("warranty", "replacement", "coverage")):
            documents = [
                doc for doc in all_documents
                if doc["file"].startswith("warranty_")
                or doc["file"] == "support_review_policy.md"
            ]
        else:
            documents = [
                doc for doc in   all_documents
                if doc["file"].startswith("wifi_")
            ]
        evidence = {
            "ticket": ticket,
            "documents": documents,
        }

    input_list.append({
        "type": "function_call_output",
        "call_id": tool_call.call_id,
        "output": json.dumps(evidence),
    })

    final_response = client.responses.create(
        model="gpt-6.2-astra",
        instructions=(
            "Draft a clear support reply using only the ticket and provided documents. "
            "Cite the source ID for every troubleshooting step. "
            "Do not invent steps, policies, or warranty decisions. "
            "If information is missing, state what needs to be confirmed. "
            "If warranty documents conflict, name both source IDs and coverage periods "
            "and ask a support agent to resolve the conflict."
            " Do not choose a policy just because its date is newer. "
            "Never approve or promise a replacement, and never send a customer reply. "
            "Label the result as a draft requiring support-agent approval."
            "Only cite a document when it directly supports the statement."
            " Do not cite documents to prove that information is missing."
            " If no guide covers the issue, say no matching guide was found and state what support must confirm."
        ),
        input=input_list,
        tools=[get_ticket_tool],
        tool_choice="none",
    )

    print("Draft reply:")
    print(final_response.output_text)
    
    approval=input("Type APPROVE to mark this draft as Approved, or anything else to reject it.").strip().upper()
    
    if approval == "APPROVE":
        print("Marked Approved for review.This did not send a message.")
    else:
        print("Not Approved.This did not send a message.")