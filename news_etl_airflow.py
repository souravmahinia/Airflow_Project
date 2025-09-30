from bs4 import BeautifulSoup
import requests
from datetime import date
import pandas as pd
import s3fs


def news_scrap():
    """Function to scrape BBC news and upload to S3"""
    try:
        url = "https://www.bbc.com/news"
        response = requests.get(url, verify=False)
        bs = BeautifulSoup(response.content, "html.parser")
        
        headlines = bs.find_all('h2')
        news_list = []
        
        for headline in headlines:
            news = {
                f'Today_News_Headline_{date.today()}': headline.text.strip()
            }
            news_list.append(news)
            print(headline.text.strip(), "\n")
        
        print(f"Total headlines found: {len(news_list)}")
        df = pd.DataFrame(news_list)
        file_name = f'my_news_{date.today()}.csv'
        df.to_csv(f"s3://airflow-basic-sorav/{file_name}", index=False)
        print(f"Successfully uploaded {len(news_list)} headlines to S3")
        
       
            
    except Exception as e:
        print(f"Error in news_scrap: {str(e)}")
        raise

def news_read():
    try:
         
        
        file_name = f'my_news_{date.today()}.csv'
        # Read the CSV file from S3
        df = pd.read_csv(f's3://airflow-basic-sorav/{file_name}')
        print(f"Successfully read {len(df)} headlines from S3")
       

    except Exception as e:
         raise





