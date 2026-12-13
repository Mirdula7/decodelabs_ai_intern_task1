responses = {
	"hello": "Hello! How can I help you today?",
	"hi": "Hello! How can I help you today?",
	"hey": "Hello! How can I help you today?",
	"how are you": "I'm doing great! Thanks for asking.",
	"how's it going": "I'm doing great! Thanks for asking.",
	"how do you do": "I'm doing great! Thanks for asking.",
	"what is your name": "I am a rule-based AI chatbot.",
	"who are you": "I am a rule-based AI chatbot.",
	"what are you": "I am a rule-based AI chatbot.",
	"tell me about yourself": "I am a rule-based AI chatbot.",
	"thanks": "You're welcome!",
	"thank you": "You're welcome!",
	"thx": "You're welcome!",
	"help": "I can respond to greetings and basic questions.",
	"what can you do": "I can respond to greetings and basic questions.",
	"commands": "I can respond to greetings and basic questions.",
	"good morning": "Good morning! Hope you have a great day.",
	"morning": "Good morning! Hope you have a great day.",
	"good night": "Good night! Sleep well.",
	"night": "Good night! Sleep well."
}
exit_commands = ["exit", "bye", "goodbye", "see you"]
print("AI Chatbot Started!")
print("Type 'exit' to quit.\n")
while True:
	user_input = input("You: ").lower().strip()
	if user_input in exit_commands:
		print("ChatBot: Goodbye! Have a nice day!")
		break
	elif user_input in responses:
		print("ChatBot:", responses[user_input])
	else:
		print("ChatBot: Sorry, I don't understand that.")