from database import supabase

response = supabase.table("conversations").select("*").execute()

print(response.data)