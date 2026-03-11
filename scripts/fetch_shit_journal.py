import httpx
import json

def fetch_shit_journal_data():
    url = "https://bcgdqepzakcufaadgnda.supabase.co/rest/v1/preprints_with_ratings_mat"
    headers = {
        "apikey": "sb_publishable_wHqWLjQwO2lMwkGLeBktng_Mk_xf5xd",
        "Authorization": "Bearer sb_publishable_wHqWLjQwO2lMwkGLeBktng_Mk_xf5xd"
    }
    params = {
        "select": "id,manuscript_title,author_name,institution,viscosity,discipline,created_at,avg_score,rating_count,weighted_score,zone",
        "order": "created_at.desc",
        "limit": 10
    }

    try:
        with httpx.Client() as client:
            response = client.get(url, headers=headers, params=params)
            if response.status_code == 200:
                data = response.json()
                return data
            else:
                print(f"Error: {response.status_code}, {response.text}")
                return None
    except Exception as e:
        print(f"Exception: {e}")
        return None

if __name__ == "__main__":
    results = fetch_shit_journal_data()
    if results:
        print(json.dumps(results, indent=4, ensure_ascii=False))
