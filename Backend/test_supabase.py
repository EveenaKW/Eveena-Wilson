from supabase_client import supabase

data = {
    "customer_id": "PERFUME_001",
    "name": "Eveena Wilson",
    "embedding_id": "FACE_EMBEDDING_001",
    "last_trial": "2026-07-11T15:30:00"
}

response = supabase.table("customers").insert(data).execute()

print("Customer added successfully!")
print(response)