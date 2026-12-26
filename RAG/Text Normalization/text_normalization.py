import re

class TextNormalization:
    def __init__(self,data):
        if type(data) == str:
            self.data = data
        else:
            print('Invalid data type')
            exit()
        
    def remove_html_tags(self)->str:
        self.data = re.sub(r'</?[a-zA-Z0-9]+>', '', self.data)
    
    def remove_urls(self)->str:
        self.data = re.sub(r'https?://www\.[a-zA-Z0-9]+\.[a-zA-Z]{2,}', '', self.data)
        
    def lowercase(self)->str:
        self.data = self.data.lower().strip()
    def expand_contractions(self)->str:
        import contractions
        self.data = contractions.fix(self.data)
        
    def handling_emojis(self)->str:
        import emoji
        try:
            option = int(input(
                '''
                    Select Option
                    Remove Emojis - Option 1
                    Text Emoji - Option 2
                '''
            ))
            if option == 1:
                self.data = emoji.replace_emoji(self.data,'')
            elif option == 2:
                self.data = emoji.demojize(self.data)
            else:
                raise ValueError('Invalid Option')
        except Exception as e:
            print(f'Error: {e}')
            
    def correct_spelling(self)->str:
        from textblob import TextBlob
        self.data = str(TextBlob(self.data).correct())
        
    def remove_duplicate_contents(self)->str:
            data =[]
            for sentence in self.data.split('\n\n'):
                if sentence not in data:
                    data.append(sentence)
            self.data = ' '.join(data)
        
    def remove_punctuation(self)->str:
        import string
        punc = string.punctuation
        self.data = re.sub(f"[{punc}]", '', self.data)
        
    def remove_whitespaces(self)->str:
        self.data = re.sub(r'\s+',' ',self.data)

    # we can skip this step if we are using spacy for lemmatization as it has its own tokenizer 
    # def tokenize(self)->str:
    #     import nltk,spacy
    #     nltk.download('punkt')
    #     from nltk.tokenize import word_tokenize
    #     self.data = word_tokenize(self.data)

    # def porter_stemmer(self):
    #     import nltk
    #     from nltk.stem import PorterStemmer
    #     porter_stemmer = PorterStemmer()
    #     for token in self.data:
    #         print(token, '--->', porter_stemmer.stem(token))

    # def snowball_stemmer(self):
    #     import nltk
    #     from nltk.stem import SnowballStemmer
    #     snowball_stemmer = SnowballStemmer(language='english')
    #     for token in self.data:
    #         print(token, '--->', snowball_stemmer.stem(token))

    # def lancaster_stemmer(self):
    #     import nltk
    #     from nltk.stem import LancasterStemmer
    #     lancaster_stemmer = LancasterStemmer()
    #     for token in self.data:
    #         print(token, '--->', lancaster_stemmer.stem(token))

    # def lemmatizer(self):
    #     from nltk.stem import WordNetLemmatizer
    #     from nltk.tokenize import word_tokenize

    #     lemmatizer = WordNetLemmatizer()
        
    #     for token in self.data:
    #         print(f'{token}---> {lemmatizer.lemmatize(token)}')
    #     for token in self.data:
    #         print(f'{token}---> {lemmatizer.lemmatize(token, 'n')}')
    #     for token in self.data:
    #         print(f'{token}---> {lemmatizer.lemmatize(token, 'v')}')
    #     for token in self.data:
    #         print(f'{token}---> {lemmatizer.lemmatize(token, 'a')}')
    #     for token in self.data:
    #         print(f'{token}---> {lemmatizer.lemmatize(token, 'r')}')
    #     for token in self.data:
    #         print(f'{token}---> {lemmatizer.lemmatize(token, 's')}')

    def nlp_text_cleaning(self) -> str:
        from nltk.stem import SnowballStemmer
        import spacy
        try:
            option = int('''1)Stemming\n2)Lemmatization''')
            if option == 1:
                stemmer = SnowballStemmer('english')
                self.data = ' '.join([stemmer.stem(token) for token in self.data.split()])

            elif option==2:
                nlp = spacy.load('en_core_web_sm')
                tokens = nlp(self.data)
                tokens = [token.lemma_ for token in tokens]
                self.data = ' '.join(tokens)

            else:
                raise ValueError('Invalid Option')

        except Exception as e:
            print(f"An error occurred: {e}")