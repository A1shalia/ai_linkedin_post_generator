# Use Few Shot Learning
import json
import pandas as pd

class FewShotPosts:
    def __init__(self, file_path="data/processed_posts.json"):
        self.df = None
        self.unique_tags = None
        self.load_posts(file_path)

    def load_posts(self, file_path):
        with open(file_path,encoding="utf-8") as f:
            posts = json.load(f)
            
            # Load LinkedIn sample posts into Dataframe
            self.df = pd.json_normalize(posts)
            self.df["length"] = self.df["line_count"].apply(self.categorize_length)
            
            # Collects all tags into a single array
            # all_tags will be pandas column
            all_tags = self.df["tags"].apply(lambda x: x).sum()
            
            # Use Set below to remove duplicates if any
            self.unique_tags = set(list(all_tags))


    # Define LinkedIn Post Length
    def categorize_length(self, line_count):
        if line_count < 5:
            return "Short"
        elif 5 <= line_count <= 10:
            return "Medium"
        else:
            return "Long"
        

    def get_tags(self):
        return self.unique_tags
    

    def get_filtered_posts(self, length, language, tag):
        df_filtered = self.df[
            (self.df['language'] == language) &
            (self.df['length'] == length) &
            # tag in tags return True / False
            # based on tag present in tags list
            (self.df['tags'].apply(lambda tags: tag in tags))
        ]

        # Use orient = records, when you need a list of dictionaries
        return df_filtered.to_dict(orient="records")


if __name__ == "__main__":
    fs = FewShotPosts()
    posts = fs.get_filtered_posts("Long", "English", "Health")
    print(posts)