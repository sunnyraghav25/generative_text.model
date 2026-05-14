from transformers import GPT2LMHeadModel, GPT2Tokenizer
import torch

class AIContentGenerator:
    def __init__(self):
        """
        Initializes the GPT-2 model and tokenizer.
        """
        print("Loading pre-trained model... Please wait.")
        # Using 'distilgpt2' for a balance of speed and performance
        self.model_name = "distilgpt2"
        self.tokenizer = GPT2Tokenizer.from_pretrained(self.model_name)
        self.model = GPT2LMHeadModel.from_pretrained(self.model_name)
        print("Model loaded successfully!")

    def generate(self, prompt, length=150):
        """
        Generates a coherent paragraph based on the input prompt.
        """
        # Convert text input to numerical tokens
        inputs = self.tokenizer.encode(prompt, return_tensors="pt")
        
        # Generate output sequence using sampling techniques
        outputs = self.model.generate(
            inputs, 
            max_length=length, 
            do_sample=True,          # Enable probabilistic sampling
            top_p=0.95,             # Nucleus sampling
            top_k=50,               # Top-K sampling
            temperature=0.7,        # Randomness control (0.7 is balanced)
            no_repeat_ngram_size=2, # Prevents repetitive phrases
            pad_token_id=self.tokenizer.eos_token_id
        )
        
        # Decode tokens back into human-readable text
        return self.tokenizer.decode(outputs[0], skip_special_tokens=True)