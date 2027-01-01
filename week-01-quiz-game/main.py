#A quiz game that reads questions from a file, asks them one by one, and shows your score at the end. It is small, fun to demo, and practises loops, conditions, functions and file reading.

import sys
def load_questions(path):
	finalout={}
	try:
		with open(path,'r') as file:
			readfile=file.read().split('\n')
			for quesans in readfile:
				if '|' in quesans:
					templis=quesans.split("|")
					finalout[templis[0]]=templis[1]
				else:
					print("warning: badly formatted question in file")
					continue
				
			return finalout
	except FileNotFoundError:
		print('question file does not exits.')
		return None

			
			
def ask_question(q):
	import random
	ques=list(q.keys())
	random.shuffle(ques)
	question=ques[random.randint(0,len(ques)-1)]
	print("question: ",question)
	ans=input("Answer: ")
	
	if ans.strip().lower()==q[question].strip().lower():
		return True
	else:
		return question
		
	
if __name__== "__main__":
	print("--------WELCOME TO THIS QUESTION GAME--------\n")
	path="questions.txt"
	all_ques=load_questions(path)
	correct=0
	incorrects=[]
	if all_ques is None:
		sys exit()
	turns=int(input("Enter the number of turns, you want to play for: "))
	total=turns
	
	while True:
		if turns==0:
			print("\n\nWell Played.")
			print(f"Total correct answers: {correct}/{total}")
			print(f"accuracy: {(correct*100)/total}")
			if len(incorrects)!=0:
				print(f"\nYour incorrect questions with answers: ")
				for writing in incorrects:
					print(f'question: {writing} \nanswer: {all_ques[writing]}')
					
			choice=input("\nDo you wish to play again?(y/n): ")
			if choice == 'y':
				incorrects=[]
				turns=int(input("\nEnter the number of turns, you want to play for: "))
				total+=turns
				continue
			else:
				print("Terminating Program.")
				break
				
		else:
			ask = ask_question(all_ques)
			if ask == True:
				print("✓correct")
				correct+=1
				
			else:
				print("X incorrect")
				incorrects.append(ask)
				
				
			turns-=1
				
			
