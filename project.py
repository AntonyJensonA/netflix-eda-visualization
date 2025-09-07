# importing libraries
import pandas as pd
import matplotlib.pyplot as plt

# load data
df = pd.read_csv("netflix_titles.csv")

# clean data
df = df.dropna(subset=['type','release_year','rating','country','duration'])

# type_counts = df['type'].value_counts()
# plt.figure(figsize=(6,4))
# plt.bar(type_counts.index,type_counts.values,color =['skyblue','orange'])
# plt.title("Number of Movies vs TV shows")
# plt.xlabel("Type")
# plt.ylabel("Count")
# plt.savefig("movies_vs_tv shows.png")
# plt.show()

# rating_counts = df['rating'].value_counts()
# plt.figure(figsize=(8,6))
# plt.pie(rating_counts, labels=rating_counts.index,autopct='%1.1f%%',startangle= 90)
# plt.title("Percentage of rating")
# plt.savefig("contents_rating.png")
# plt.show()

# movie_df = df[df['type'] == 'Movie'].copy()
# movie_df['duration_int'] = movie_df['duration'].str.replace(' min','').astype(int)
# plt.figure(figsize=(8,6))
# plt.hist(movie_df['duration_int'],bins= 30,color='purple',edgecolor ='black')
# plt.title("Distribution of movie durations")
# plt.xlabel("Duration (minutes)")
# plt.ylabel("Number of Movies")
# plt.savefig("movie_ duration-histogram.png")
# plt.show()

# release_counts = df['release_year'].value_counts().sort_index()
# plt.figure(figsize=(10,6))
# plt.scatter(release_counts.index,release_counts.values,color ='red')
# plt.title("Release year vs no of shows")
# plt.xlabel("Release Year")
# plt.ylabel("Number of shows")
# plt.savefig("release_year_scatter.png")
# plt.show()

# country_counts = df['country'].value_counts().head(10)
# plt.figure(figsize=(10,6))
# plt.barh(country_counts.index,country_counts.values,color ='red')
# plt.title("Top 10 countries by Number of Shows")
# plt.ylabel("Country")
# plt.xlabel("Number of shows")
# plt.savefig("top10_countries.png")
# plt.show()

content_by_year = df.groupby(['release_year','type']).size().unstack().fillna(0)
fig,ax =plt.subplots(1,2,figsize =[12,5])
ax[0].plot(content_by_year.index,content_by_year['Movie'],color ='blue')
ax[0].set_title("Movies released per year")
ax[0].set_xlabel('Year')
ax[0].set_ylabel('Number of Movies')

ax[1].plot(content_by_year.index,content_by_year['TV Show'],color ='orange')
ax[1].set_title("TV shows released per year")
ax[1].set_xlabel('Year')
ax[1].set_ylabel('Number of TV shows')

fig.suptitle("Comparison between Movies and TV shows released per year")
plt.tight_layout()
plt.savefig("Movies_vs_TVshows.png")
plt.show()