
import pyautogui
import time

# List of search terms
search_terms = ["Tiktok", "Coinbase", "AI in sports betting", "Healthcare", "Tiktok", "Coinbase", "AI in sports betting", "Healthcare", "Tiktok", "Coinbase", "AI in sports betting", "Healthcare", "Tiktok", "Coinbase", "AI in sports betting", "Healthcare", "Tiktok", "Coinbase", "AI in sports betting", "Healthcare", "Tiktok", "Coinbase", "AI in sports betting", "Healthcare", "Tiktok", "Coinbase", "AI in sports betting", "Healthcare", "Tiktok", "Coinbase", "AI in sports betting", "Healthcare", "Tiktok", "Coinbase", "AI in sports betting", "Healthcare", "Tiktok", "Coinbase", "AI in sports betting", "Healthcare", "Tiktok", "Coinbase", "AI in sports betting", "Healthcare"]

def focus_firefox():
    # Prompt user to manually focus Firefox window
    print("Please focus your Firefox window and place the cursor in the Google search box.")
    time.sleep(5)  # Give user time to focus

def type_and_search(term):
    pyautogui.typewrite(term)
    pyautogui.press('enter')
    time.sleep(3)  # Wait for results to load

focus_firefox()
for term in search_terms:
    type_and_search(term)
    time.sleep(2)
