from flask import Flask, render_template
from newsapi import NewsApiClient

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
      
    newsapi = NewsApiClient(api_key='470f168bca9c40d89e95526226d2fa2a')
    topheadlines = newsapi.get_top_headlines(sources='al-jazeera-english')
    
    articles = topheadlines['articles']
    news = []
    desc = []
    img = []
    
    link = []
    for i in range(len(articles)):
        myarticles = articles[i]
        news.append(myarticles['title'])
        desc.append(myarticles['description'])
        img.append(myarticles['urlToImage'])
        link.append(myarticles['url']) 
    
    mylist = zip(news, desc, img, link)
    return render_template('index.html', context=mylist)  

if __name__ == "__main__":
    app.run(debug=True)