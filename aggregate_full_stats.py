import csv
import glob
import os
import json

def aggregate_full_data(directory):
    # Use parent directory for original files
    files = sorted(glob.glob(os.path.join(directory, "..", "NBA_*_Shots.csv")))
    results = []
    
    for file in files:
        year = os.path.basename(file).split('_')[1]
        
        print(f"Processing {year} for full season stats...")
        try:
            with open(file, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                total_attempts = 0
                game_ids = set()
                
                curry_attempts = 0
                curry_game_ids = set()
                
                for row in reader:
                    # Filter for 3-pointers only
                    if row.get('SHOT_TYPE') != '3PT Field Goal':
                        continue
                        
                    total_attempts += 1
                    game_ids.add(row['GAME_ID'])
                    
                    if row['PLAYER_NAME'].upper() == 'STEPHEN CURRY':
                        curry_attempts += 1
                        curry_game_ids.add(row['GAME_ID'])
                
                unique_games = len(game_ids)
                avg_per_game = total_attempts / unique_games if unique_games > 0 else 0
                
                curry_unique_games = len(curry_game_ids)
                curry_avg_per_game = curry_attempts / curry_unique_games if curry_unique_games > 0 else 0
                
                results.append({
                    "year": year,
                    "total_attempts": total_attempts,
                    "unique_games": unique_games,
                    "avg_per_game": round(avg_per_game, 2),
                    "curry_attempts": curry_attempts,
                    "curry_games": curry_unique_games,
                    "curry_avg_per_game": round(curry_avg_per_game, 2)
                })
        except Exception as e:
            print(f"Error processing {file}: {e}")
            
    return results

if __name__ == "__main__":
    current_dir = "/Users/jitheshkaviyarasu/Downloads/NBA Shot Attempts (2004-25)/Filtered_Output"
    data = aggregate_full_data(current_dir)
    
    output_path = os.path.join(current_dir, "nba_full_3pa_trends.json")
    with open(output_path, "w") as f:
        json.dump(data, f, indent=4)
        
    print(f"Aggregation complete. Data saved to {output_path}")
