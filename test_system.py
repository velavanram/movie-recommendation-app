import pandas as pd
import pickle

# Load the data
movies = pd.read_parquet('artifacts/movies.parquet')
with open('artifacts/similarity.pkl', 'rb') as f:
    similarity = pickle.load(f)

print('✅ Movie Recommender System is ready!')
print(f'📊 Dataset: {len(movies)} movies loaded')
print(f'🔍 Similarity matrix: {similarity.shape[0]}x{similarity.shape[1]}')
print('\n🎬 Sample movies:')
for i in range(5):
    print(f'{i+1}. {movies.iloc[i]["title"]} - {movies.iloc[i]["genres"]}')

print('\n🌐 App is running at: http://localhost:8501')
print('🎯 You can now search for movies and get recommendations!')

