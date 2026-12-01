'''
Acceptance criteria You should be able to call your function (fetch_greenhouse_data) from main.py and inspect the number of available jobs and the structure of an individual posting.

Last Modified: 2024-12-01 | 01:08 PM ESTs
'''

from src.ingestion.greenhouse import fetch_greenhouse_data


def main():
    # Greenhouse company board tokens
    companies = {
        "Stripe": "stripe",
        "Cloudflare": "cloudflare",
        "Databricks": "databricks"
    }

    for company_name, board_token in companies.items():

        print(f"\nCompany: {company_name}")

        # Fetch job postings
        job_data = fetch_greenhouse_data(board_token)

        if job_data:
            # Display number of active jobs
            print(f"Active jobs: {len(job_data)}")

            # Display first job title
            first_job = job_data[0]
            print(f"First job title: {first_job.get('title', 'Not available')}")

            # Display available fields
            print(f"Available fields: {list(first_job.keys())}")

        else:
            print("Active jobs: 0")
            print("First job title: No jobs available")
            print("Available fields: []")


if __name__ == "__main__":
    main()
