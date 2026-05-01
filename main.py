from agents.orchestrator import orchestrator
from memory.memory import Memory

def main():
    print("🍽️ NovaBite AI Assistant is running...")
    print("Type 'exit' to stop.\n")
    
    memory = Memory()
    
    while True:
        query = input("User: ")

        if query.lower() == "exit":
            print("Bye 👋")
            break
        
        memory.add("user", query)
        
        response = orchestrator(query,memory)
        
        memory.add("assistant", response)
        

        print("\nBot:", response)
        print("-" * 50)


if __name__ == "__main__":
    main()