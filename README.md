# Team 1:
Done by
Guo Hua Ang
Heng Yiren, Jannai
Liow Zhi Hao
Melissa Leong Sze En
Mohamed Taufik Bin Mohamed Tajudeen

# Overview

This project solution is a travel planning assistant that does the following:
1. Receive a travel destination and more details from the user input.
2. The message from the user input will be sent to the coordinator agent to determine the most suitable agent(s) (itinerary, budget and/or advisor agent) to gather information about the trip.
3. The chosen agent(s) will be routed by the coordinator agent to gather information, one at a time.
4. When sufficient information or a maximum volley of 3 is reached, the coordinator agent ends. Past conversations will be sent to the summarizer agent to summarize the information as output to the user.

The goal of this project solution is to provide budget, itinerary and/or advices to the user based on his/her desired travel destination.

## Set up
Refer to the requirements.txt to know which libraries to install.

## Run
To run, enter the following in your command line if you are using python version lower than version 3.
python main.py

Otherwise, if you run python 3, enter the following:
python3 main.py