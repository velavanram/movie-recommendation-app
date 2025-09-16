import requests
import os

# Test the API key
api_key = "f9dd55380822467f954e51af4c864ba1"

print("🔑 Testing TMDB API Key...")
print(f"API Key: {api_key[:10]}...{api_key[-10:]}")

try:
    # Test API call
    url = "https://api.themoviedb.org/3/search/movie"
    params = {
        'api_key': api_key,
        'query': 'Avatar',
        'year': 2009
    }
    
    response = requests.get(url, params=params, timeout=10)
    
    print(f"✅ Status Code: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        results = data.get('results', [])
        print(f"🎬 Found {len(results)} movies")
        
        if results:
            movie = results[0]
            print(f"📽️ Sample Movie: {movie['title']} ({movie.get('release_date', 'N/A')})")
            
            # Check for poster
            poster_path = movie.get('poster_path')
            if poster_path:
                poster_url = f"https://image.tmdb.org/t/p/w500{poster_path}"
                print(f"🖼️ Poster URL: {poster_url}")
                print("✅ API Key is working! Real posters will be loaded.")
            else:
                print("❌ No poster found for this movie")
        else:
            print("❌ No movies found")
    else:
        print(f"❌ API Error: {response.status_code}")
        print(f"Response: {response.text}")
        
except Exception as e:
    print(f"❌ Error: {e}")

print("\n🌐 App should now show real movie posters!")

