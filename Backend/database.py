from supabase_client import supabase
from datetime import datetime, timedelta


# ---------------------------------
# Generate Customer Code
# ---------------------------------
def generate_customer_code():

    response = (
        supabase.table("customers")
        .select("customer_code")
        .order("customer_code", desc=True)
        .limit(1)
        .execute()
    )

    if not response.data:
        return "CUST-0001"

    last_code = response.data[0]["customer_code"]

    number = int(last_code.split("-")[1]) + 1

    return f"CUST-{number:04d}"


# ---------------------------------
# Add New Customer
# ---------------------------------
def add_customer(customer_id):

    now = datetime.now()

    customer_code = generate_customer_code()

    data = {
        "customer_id": customer_id,
        "customer_code": customer_code,
        "first_trial": now.isoformat(),
        "last_attempt": now.isoformat(),
        "next_allowed": (now + timedelta(hours=24)).isoformat(),
        "trial_count": 1
    }

    return (
        supabase.table("customers")
        .insert(data)
        .execute()
    )


# ---------------------------------
# Get Customer
# ---------------------------------
def get_customer(customer_id):

    response = (
        supabase.table("customers")
        .select("*")
        .eq("customer_id", customer_id)
        .execute()
    )

    if response.data:
        return response.data[0]

    return None


# ---------------------------------
# Update Last Attempt
# ---------------------------------
def update_last_attempt(customer_id):

    return (
        supabase.table("customers")
        .update({
            "last_attempt": datetime.now().isoformat()
        })
        .eq("customer_id", customer_id)
        .execute()
    )


# ---------------------------------
# Successful Trial
# ---------------------------------
def update_successful_trial(customer):

    now = datetime.now()

    return (
        supabase.table("customers")
        .update({
            "first_trial": now.isoformat(),
            "last_attempt": now.isoformat(),
            "next_allowed": (now + timedelta(hours=24)).isoformat(),
            "trial_count": customer["trial_count"] + 1
        })
        .eq("customer_id", customer["customer_id"])
        .execute()
    )