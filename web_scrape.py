##学んだこと
""" 
スクレイピングは基本的に「取得→解析→抽出」の工程を組む
Webデータへのアクセスと取得  →  requests.get(), .text
HTMLの解析と情報抽出        →  BeautifulSoup(), .find_all()
取得データの成型と品質向上   →  .strip()
成果のファイルへの保存      →   with open(), f.write(), '\n' 
"""

# requestsライブラリをインポート
import requests
from bs4 import BeautifulSoup
import csv

# アクセスしたいWebサイトのURL
url = 'https://news.yahoo.co.jp/'

# URLにアクセスし、レスポンスを取得
response = requests.get(url)

# 取得したレスポンスから、WebサイトのHTML(テキスト)を取り出す
html_content = response.text

site_code = response.status_code


try:
    if site_code == 200:
        # BeatifulSoupオブジェクトを作成し、HTMLを解析する
        # 解析エンジンとして一般的に使われる「html.parser」を指定
        soup = BeautifulSoup(html_content, 'html.parser')

        # 解析されてたデータから、Webサイトのタイトル(<title>タグの内容)を抽出
        # .titleは、HTMLの<title>タグを探すメソッド
        title_tag = soup.title

        # title_tagという変数には、<title>タグ全体(例:<title>Yahoo!ニュース</title>)が格納されている
        site_title = title_tag.text

        # HTMLの解析が完了したsoupオブジェクトから、見出しを抽出する
        # 検索条件:タグがpであり、クラス名が'news-title'である要素をすべて取得
        all_titles = soup.find_all('a', class_='sc-1nhdoj2-1 hKGArG')

        # 保存するファイル名を指定
        file_name = 'news_titles.csv'

        # ファイル書き込みモード('w')で開き、日本語が扱えるようにエンコードを設定
        with open(file_name, 'w', encoding='utf-8') as f:
            # csv_writerオブジェクトを作成する(これでファイルにCSV形式で書き込めるようになる)
            csv_writer = csv.writer(f)
            csv_writer.writerow(['見出し'])

            print(f"--- ニュース見出しを{file_name}に保存中---")

            print(f"Webサイトのタイトル: {site_title}")
            print(" --- 取得したニュース見出し--- ")
            for title_tag in all_titles:
                # タグからタイトルの取り出し
                raw_title = title_tag.text

                # 取得したテキストの先頭と末尾にある不要な空白や改行を除去
                cleaned_title = raw_title.strip()

                csv_writer.writerow([cleaned_title])

                # ファイルに成型済みテキストを書き込む
                # 重要な点:書き込んだ後に開業しないと、すべてが一行につながってしまう
                # f.write(cleaned_title + '\n')

                # 成型後の見出しを表示
                print(cleaned_title)

        print(f"保存が完了しました。ファイル: {file_name} を確認してください。")
    else:
        print(f"エラーが発生したで、アクセス失敗や！ (エラーコード{site_code})")
        exit()

except requests.exceptions.RequestException as e:
    print("-" * 30)
    print("インターネット接続やURLに間違いがないか確認してください。")
    print("-" * 30)
    exit()

