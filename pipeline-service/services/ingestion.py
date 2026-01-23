import requests
import dlt

FLASK_URL = "http://mock-server:5000/api/customers"

@dlt.resource(
    name="customers",
    primary_key="customer_id",
    write_disposition="merge"   # UPSERT
)
def customers_resource():
    page = 1
    limit = 10

    while True:
        response = requests.get(
            FLASK_URL,
            params={"page": page, "limit": limit}
        )
        response.raise_for_status()

        payload = response.json()
        data = payload.get("data", [])

        if not data:
            break

        for customer in data:
            yield customer

        page += 1


def ingest_customers():
    pipeline = dlt.pipeline(
        pipeline_name="customer_pipeline",
        destination="postgres",
        dataset_name="public"
    )

    load_info = pipeline.run(customers_resource())

    # total records processed
    records_processed = sum(
        load_info.load_packages[0].jobs.values()
    )

    return records_processed
