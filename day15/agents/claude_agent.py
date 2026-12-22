import os 
from dotenv import load_dotenv
import anthropic
import logging

load_dotenv()
logging.basicConfig(
    filename="logs/agent.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger("claudeAgent")
logger.info("program started")

class ClaudeAgent:
    def __init__(self, name, systemprompt, model= None):
        self.name = name
        self.systemprompt = systemprompt
        self.model = "claude-haiku-5-5"
        api_key = os.getenv("ANTHROPIC_API_KEY")

        if not api_key:
            raise ValueError("API key not found")
        self.client = anthropic.Anthropic(api_key = api_key)
        self.conversation_hist = []
       
    
    def chat(self, user_input):
        self.conversation_hist.append(
            {
                "role" : "user",
                "content" : user_input
            })
        
        
        response = self.client.messages.create(
                model = self.model,
                max_tokens = 1024,
                system = self.systemprompt,
                messages = self.conversation_hist
            )
        assistance_resp = " ".join(
                block.text for block in response.content 
                if block.type == "text"
            )
            
        self.conversation_hist.append(
                {
                "role" : "assistant",
                "content" : assistance_resp
                }
            )   
           
        return assistance_resp