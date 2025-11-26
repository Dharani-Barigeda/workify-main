from astrapy import DataAPIClient

# Initialize the client
client = DataAPIClient("YOUR_ASTRA_DB_TOKEN_HERE")
db = client.get_database_by_api_endpoint(
  "https://addb0483-9e21-40b8-932c-9c368650c1b9-us-east-2.apps.astra.datastax.com"
)

print(f"Connected to Astra DB: {db.list_collection_names()}")