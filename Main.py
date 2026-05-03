import colorama
from colorama import Fore, Style
from textblob import TextBlob
colorama.init()
print(f"{Fore.CYAN}Welcome to the setiment spy!{Style.RESET_ALL}")
user_name = input(f"{Fore.MAGENTA}What is your name: {Style.RESET_ALL}").strip()
if not user_name:
    user_name = "Mystery"
conversation_his = []
print(f"{Fore.CYAN}Hello Agent {user_name}!")
print("Write a sentense and I will tell you what you are feeling!")
print(f"Keys: {Fore.YELLOW}reset, history{Fore.YELLOW}, exit{Fore.YELLOW}")
while True:
    Sentence = input(f">> {Fore.WHITE}").lower().strip()
    if not Sentence:
       print("Please enter a sentence or a key!")
       continue
    elif Sentence == "exit":
        print(f"Exciting sentiment spy! Bye Agent {user_name}!")
        break
    elif Sentence == "reset":
        conversation_his.clear()
        print("Conversation cleared!")
        continue
    elif Sentence == "history":
        if not conversation_his:
            print("There is no current conversation history!")
            continue
        else:
            for id,(Sentence,polarity,sentimenttype) in enumerate(conversation_his,start = 1):
                if sentimenttype=="positive":
                    emoji = "😊"
                elif sentimenttype == "negetive":
                    emoji = "☹️"
                else:
                    emoji = "😑"
            print(f"{id} {emoji} {Sentence} Polarity = {polarity:.2f} {sentimenttype} Sentiment detected")
            continue
    else:
        polarity = TextBlob(Sentence).sentiment.polarity
        if polarity>0.25:
            sentimenttype = "positive"
            emoji = "😊"
        elif polarity<-0.25:
            sentimenttype = "negative"
            emoji = "☹️"
        else:
            sentimenttype = "Neutral"
            emoji = "😑"
        conversation_his.append((Sentence,polarity,sentimenttype))
        print(f" {emoji} {Sentence} Polarity = {polarity:.2f} {sentimenttype} Sentiment detected")



