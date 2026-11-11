# Data Card — Film Releases on TMDB (2018–2023)

Pair names: Mohamed Ali Tewfik Hamlil, Yousra Amachat  
Source (from the curated list): TMDB API  
Registered scope (as declared at M0): Movies released between 2018 and 2023 to mine and contrast how specific genre popularities evolved across the pre-pandemic, mid-pandemic, and post-pandemic eras.

## Source
We used the main Movie Database (TMDB) platform, specifically the discover endpoint (GET /3/discover/movie) to pull our main lists, and the genre endpoint (GET /3/genre/movie/list) to check what the genre codes mean.

## Collection method & dates
The data was collected using a python script called acquire_movies.py on 2026-10-03, finishing at 12:17. The script used the requests library to go through the API year by year, sorting movies by popularity. It went through the pages one by one until it hit the platform limit of 500 pages per year. We saved everything in a local cache folder so we did not overload the server, and the exact query logs are saved in acquisition_log.json.

## Scope & size
The scope is how specific genre popularities evolved of movies released between 2018 and 2023 (the pre-pandemic, mid-pandemic, and post-pandemic eras) The raw file has 60,000 rows and 10 columns, which represents the 10,000 most popular movies for each of the six years. After running our final cleaning and column creation pipeline in the notebook, the matrix changes to a clean shape of 60,000 rows and 13 columns.

## Schema
- original_language (text): The language code of the movie. It has a big imbalance because English is used for over half the dataset (30,432 rows).
- release_date (text): The release date written as YYYY-MM-DD. It is a normal date string with no specific timezone offsets or time hours.
- popularity (float): A number showing how much a movie was being searched for on the day we pulled it.
- vote_average (float): The average score from 0 to 10. It drops to 0.0 for 26,858 movies that have no user votes.
- vote_count (int): The total number of user ratings. It stands at exactly 0 for 44.8% of our dataset (26,901 movies).
- is_unrated / unrated_streaming_flag (bool): True/False flags we created to track the movies that have zero user ratings.
- is_genre_missing / empty_genre_flag (bool): True/False flags we made to track 7,994 movies (13.3%) that had empty list brackets instead of real genres.
- is_overview_blank (bool): True/False flags tracking 4,668 movies (7.8%) where the description text was completely blank.
- popularity_tier (category): A category split that divides our movies into low popularity and high popularity halves.
- is_language_unknown (bool): A True/False marker tracking 301 specific movies that had an unknown language code written as xx.

## Known biases & limitations
- Popularity Cut: Because we only kept the top 10,000 movies per year out of more than 20,000 available on the site, minor indie movies are under-represented. Any conclusions we draw will only apply to popular films.
- Snapshot Bias: Popularity changes daily. Recent movies get a boost from recent searches, while older ones only show up if they accumulated long-term attention.
- Missing Ratings: Almost 45% of the data has no user votes at all. This means their 0.0 average score is an automatic placeholder, not a bad review.
- Language Bias: English films make up more than half the rows because the active voting community on TMDB is heavily Western.
- Production Shifts: While we have exactly 10,000 rows for every single year, the types of movies change over time. During the pandemic years of 2020 and 2021, big theater blockbusters were delayed, which forced a massive wave of smaller, unrated streaming releases into our data collection.

## License / ToS
The data is made available under the standard TMDB API terms, which allow free use for non-commercial university research projects. The terms state that we must include the following text in our documentation: "This product uses the TMDB API but is not endorsed or certified by TMDB." We are not allowed to redistribute the raw data files, so the raw parquets stay safe on our local machines and we only share our code and file shapes.

## GDPR note
This dataset does not contain personal data under GDPR rules. We did not collect user accounts, profile names, private reviews, or individual tracking history. All rating scores are numbers mixed together as global aggregates. Movie titles and plot text might mention famous directors or actors in their official professional work, but no field identifies private citizens. To make sure we follow data minimization, our final cleaning block drops the text fields (title, overview, id) and the empty adult column entirely, leaving only anonymous values for the mining step.
