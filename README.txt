# README – Columbus Crime Analysis

## Project Title
Performing Crime Analysis to Identify Patterns and Trends in the City of Columbus, Ohio

## Description
This project uses Python to analyze reported crime incidents in Columbus, Ohio. The analysis examines incident categories, yearly and monthly patterns, weekday distributions, and geographic concentrations across Columbus communities and ZIP Codes.

## Related Publications
- ResearchGate (Preprint): https://www.researchgate.net/publication/419453006_Performing_Crime_Analysis_to_Identify_Patterns_and_Trends_in_the_City_of_Columbus_Ohio_USA
- Academia.edu (Unpublished Research Report): https://www.academia.edu/184238111/RESEARCH_PROJECT_CRIME_ANALYSIS_and_BIG_DATA_ANALYTICS_PERFORMING_CRIME_ANALYSIS_TO_IDENTIFY_PATTERNS_AND_TRENDS_IN_THE_CITY_OF_COLUMBUS_OHIO_USA

## Requirements
- Python 3
- Anaconda
- Spyder
- Pandas
- Matplotlib

## Dataset
File: Columbus_Crime_Cleaned.csv

The dataset contains 248,926 records and 24 columns. It was obtained from the City of Columbus Open Data Portal and filtered to include Columbus records.

## How to Run
1. Place Columbus_Crime_Analysis.py and Columbus_Crime_Cleaned.csv in the same folder.
2. Open Anaconda Navigator.
3. Launch Spyder.
4. Open Columbus_Crime_Analysis.py.
5. Click Run or press F5.
6. Review the analysis results in the Spyder console.
7. Open the Graphs folder to view the five generated graphs.

## Program Sections
1. Import libraries.
2. Load and inspect the dataset.
3. Convert incident dates and prepare time variables.
4. Analyze incident categories.
5. Analyze yearly and monthly incident counts.
6. Analyze incidents by weekday.
7. Analyze geographic distribution by community and ZIP Code.
8. Check missing values, exact duplicates, and repeated incident numbers.
9. Generate and save five graphs.

## Output
The program generates five PNG graphs:
- Graph1_Incident_Categories.png
- Graph2_Annual_Incidents.png
- Graph3_Monthly_Incidents.png
- Graph4_Weekday_Incidents.png
- Graph5_Community_Incidents.png

## Data Source
City of Columbus Open Data Portal:
https://opendata.columbus.gov/