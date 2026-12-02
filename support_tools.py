import sqlite3
from pathlib import Path

def get_ticket(ticket_id,db_path="data/northstar_support.db"):
    connection= sqlite3.connect(db_path)
    connection.row_factory = sqlite3.Row
    
    query="""
        SELECT
            t.tic_id,
            c.cust_id,
            c.cust_name,
            o.ord_id,
            o.model_name,
            o.purchase_date,
            t.cust_question,
            t.status
        FROM tickets as t
        JOIN orders as o ON t.ord_id = o.ord_id
        JOIN customers as c ON o.cust_id = c.cust_id
        WHERE t.tic_id = ?
    """
    
    row = connection.execute(query,(ticket_id,)).fetchone()
    connection.close()
    
    if row is None:
        return None
    
    return dict(row)

def search_documents(question,docs_dir="data",limit=3):
    words =[
        word.lower().strip(".,?!")
        for word in question.split()
        if(len(word.strip(".,?!")))>=4
    ]
    
    if not words:
        return []
    
    matches = []
    
    for path in Path(docs_dir).glob("*.md"):
        if path.name == "data_schema.md":
            continue
        
        content = path.read_text(encoding="utf-8")
        lower_content = content.lower()
        matched_words =  [word for word in words if word in lower_content]
        
        if matched_words:
            matches.append({
                "file" : path.name,
                "score": len(matched_words),
                "content": content
            })
            
    matches.sort(key = lambda item: item["score"],reverse=True)
    return matches[:limit]

def check_warranty_conflicts(docs_dir="data"):
    policies = []

    for path in Path(docs_dir).glob("warranty_*.md"):
        content = path.read_text(encoding="utf-8")
        coverage_months = None

        for line in content.splitlines():
            if "covered for" in line.lower():
                for word in line.split():
                    if word.isdigit():
                        coverage_months = int(word)
                        break

        if coverage_months is not None:
            policies.append({
                "file": path.name,
                "coverage_months": coverage_months,
                "content": content,
            })

    coverage_periods = {
        policy["coverage_months"] for policy in policies
    }
    conflict = len(coverage_periods) > 1

    if not policies:
        reason = "No warranty coverage details were found."
    elif conflict:
        reason = "The documents give different coverage periods; ask a support person which policy applies."
    else:
        reason = "No difference in coverage periods was found."

    return {
        "conflict": conflict,
        "human_review_required": conflict or not policies,
        "reason": reason,
        "policies": policies,
    }
        
    
def prepare_escalation(ticket_id, reason, db_path="data/northstar_support.db"):
    ticket =  get_ticket(ticket_id,db_path)
    
    if ticket is None:
        return{
            "error" : f"Ticket {ticket_id} was not found",
            "sent" : False,
        }
    
    return{
        "ticket_id" : ticket_id,
        "customer_name" : ticket["cust_name"],
        "model_name" : ticket["model_name"],
        "reason" : reason,
        "status" : "WAITING_FOR_HUMAN_REVIEW",
        "sent" : False
    }  
    


