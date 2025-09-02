import sys
import os
import glob

class Grep:
    def __init__(self):  # 初期化メソッド
        self.args = sys.argv
        
        # 引数チェック
        if len(self.args) < 2:
            print("ファイルと検索文字を入力してください")
            sys.exit(1)
        elif len(self.args) < 3:
            print("検索文字を入力してください")
            sys.exit(1)

        # インスタンス変数として保持
        self.path = self.args[1]
        self.word = self.args[2]


    def do_grep(self): #grep関数
        lineno = 0 #ファイル上の行番号を定義

        #ファイルの場合
        if os.path.isfile(self.path):
           f = open(self.path,'r') #読み込みモードで開く
           #with open(self.path, 'r') as f:  # with でファイルを安全に開く      
           for line in f:
               lineno += 1 #ファイル上の行番号
               if self.word in line:
                   print(f"行番号:{lineno},{line}", end='')
                   
               elif self.word.lower() in line:
                   print(f"行番号:{lineno},{line}", end='')
               elif self.word.upper() in line:
                   print(f"行番号:{lineno},{line}", end='')
                   
           f.close()
           
        #ディレクトリの場合
        else:
             f_list = glob.glob(os.path.join(self.path,"*")) #親ディレクトリ内のファイルを取得するためにself.pathにワイルドカードをつける    
             #f_list = glob.glob(self.path)→f_list = glob.glob(os.path.join(self.path,"*"))           
             for filename in f_list:
                 if os.path.isfile(filename):
                     f = open(filename,'rb') #バイナリモードで開く
                     
                     for line in f:
                         # ここで decode に errors='ignore' を指定
                         text_line = line.decode('utf-8', errors='ignore')
                         
                         lineno += 1 #ファイル上の行番号
                         
                         if self.word in text_line:
                            print(f"行番号:{lineno},{text_line}", end='')
                         elif self.word.lower() in text_line:
                            print(f"行番号:{lineno},{text_line}", end='')
                         elif self.word.upper() in text_line:
                             print(f"行番号:{lineno},{text_line}", end='')
                     
                     f.close()
                 
                 else:
                     #ディレクトリならスキップ
                     continue


class Main: #grep呼び出し関数
    def run(self):
        grep = Grep()
        grep.do_grep()


if __name__ == "__main__":
    app = Main()
    app.run()
