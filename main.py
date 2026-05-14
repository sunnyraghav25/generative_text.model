from generator import AIContentGenerator

def run_app():
    """
    Main function to handle user interaction and output generation.
    """
    # Initialize the generator class
    ai_bot = AIContentGenerator()
    
    print("\n" + "="*40)
    print(" INTERN TASK-4: GENERATIVE TEXT MODEL ")
    print("="*40)
    print("Type 'exit' to close the program.")
    
    while True:
        # Get topic/seed text from user
        prompt = input("\nEnter your topic or prompt: ")
        
        if prompt.lower() == 'exit':
            print("Closing the generator. Goodbye!")
            break
        
        if not prompt.strip():
            print("Please enter a valid prompt.")
            continue
            
        print("\nGenerating coherent paragraph...")
        
        try:
            # Call the generate method
            result = ai_bot.generate(prompt)
            
            # Display the result
            print("\n" + "-"*20 + " GENERATED TEXT " + "-"*20)
            print(result)
            print("-" * 56)
            
        except Exception as e:
            print(f"An error occurred: {e}")

if __name__ == "__main__":
    run_app()