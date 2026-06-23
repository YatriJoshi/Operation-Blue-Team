import time
import os
import sys  # Day 7 Addition: Needed to read command-line interface arguments
from datetime import datetime

# --- ANSI COLOR CODES ---
RESET = "\033[0m"
RED = "\033[31m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
CYAN = "\033[36m"
BOLD = "\033[1m"

# --- GLOBAL TRACKING VARIABLES ---
security_score = 100
system_integrity = 100
highest_saved_score = 100  

# --- AUTOMATED SECURITY LOGGER ---
def log_incident(action_summary, status_outcome):
    filename = "security_logs.txt"
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"[{current_time}] EVENT: {action_summary} | OUTCOME: {status_outcome}\n"
    with open(filename, "a") as log_file:
        log_file.write(log_entry)

# --- DAY 7 FLAG MANAGEMENT: READ LOGS DIRECTLY ---
def print_developer_logs():
    """Day 7 Addition: Reads out the audit trail file directly into the console."""
    filename = "security_logs.txt"
    print(f"\n{YELLOW}============= [💻 DEVELOPER MODE: SYSTEM LOGS] ============={RESET}")
    
    if os.path.exists(filename):
        with open(filename, "r") as log_file:
            logs = log_file.readlines()
            # Show the last 10 security incidents to keep it clean
            for line in logs[-10:]:
                print(CYAN + line.strip() + RESET)
    else:
        print(f"{RED}[X] Error: No log file found yet. Play a game session first!{RESET}")
        
    print(f"{YELLOW}============================================================{RESET}\n")

# --- FILE I/O OPERATIONS ---
def load_highest_score():
    global highest_saved_score
    filename = "highest_score.txt"
    if os.path.exists(filename):
        try:
            with open(filename, "r") as file:
                content = file.read().strip()
                if content:
                    highest_saved_score = int(content)
        except ValueError:
            highest_saved_score = 100

def save_highest_score(final_score):
    global highest_saved_score
    filename = "highest_score.txt"
    if final_score > highest_saved_score:
        highest_saved_score = final_score
        with open(filename, "w") as file:
            file.write(str(final_score))
        print(f"\n💾 [{GREEN}SYSTEM INFO{RESET}]: {YELLOW}{BOLD}New High Score saved to file! New Record: {final_score}{RESET}")
        log_incident("NEW HIGH SCORE ACHIEVED", f"Score set to {final_score}")

def display_status():
    print("\n" + CYAN + "=" * 50 + RESET)
    print(f"📊 {BOLD}SYSTEM STATUS{RESET} -> Security Score: {GREEN}{security_score}{RESET} | Integrity: {RED}{system_integrity}%{RESET}")
    print(f"🏆 {BOLD}ALL-TIME HIGH RECORD:{RESET} {YELLOW}{highest_saved_score}{RESET}")
    print(CYAN + "=" * 50 + RESET)

def game_intro():
    live_date = datetime.now().strftime("%Y-%m-%d")
    print(RED + "==================================================" + RESET)
    print(RED + "🚨   OPERATION: BLUE TEAM - SECURE THE SERVER  🚨" + RESET)
    print(RED + "==================================================" + RESET)
    time.sleep(1)
    print(f"\n[{RED}SYSTEM ALERT{RESET}]: [{live_date}] | 02:14 AM - UNUSUAL TRAFFIC DETECTED")
    print("You are the lone security analyst on the night shift.")
    print("-" * 50)
    log_incident("GAME SESSION STARTED", "Analyst initiated security monitoring loop.")

# --- CHOICES & LOGIC FUNCTIONS ---
def honeypot_phase():
    global security_score, system_integrity
    
    print(f"\n[{YELLOW}🔄{RESET}] INTERESTING: The honeypot redirected the traffic!")
    print("The hacker is trapped in the fake server.")
    print("You have a small window time. What do you do next?")
    print("  A) -> Download the hacker's malware tools for analysis.")
    print("  B) -> Alert the infrastructure team to patch the real server vulnerability.")
    
    honeypot_choice = input("\nEnter your next move (A or B): ").strip().upper()
    
    if honeypot_choice == "A":
        print(f"\n[{RED}X{RESET}] {RED}RISK FAILURE: While downloading the malware, a hidden script{RESET}")
        print(f"{RED}executed on your machone and locked your terminal. Game Over.{RESET}")
        security_score -= 50
        system_integrity = 0
        log_incident("HONEYPOT PHASE - OPTION A", "CRITICAL FAILURE: Malware download triggered terminal lockdown.")
        return True 
    elif honeypot_choice == "B":
        print(f"\n[{GREEN}✅{RESET}] {GREEN}SUCCESS: The infrastructure team patched the vulnerability just in time!{RESET}")
        print(f"{GREEN}While the hacker was distracted. You successfully defended the enterprise network!{RESET}")
        security_score += 50
        log_incident("HONEYPOT PHASE - OPTION B", "SUCCESS: Infrastructure patched server; hacker mitigated.")
        return False  
    else:
        print(f"\n[{YELLOW}?{RESET}] {YELLOW}INVALID CHOICE: You hesitated. The hacker realized it was a honeypot and broke out.{RESET}")
        system_integrity -= 40
        log_incident("HONEYPOT PHASE - INVALID", "WARNING: Indecision allowed hacker breakout.")
        return True 

def first_choice():
    global security_score, system_integrity
    
    display_status() 
    print("\nThe firewall is starting to buckle. What is your move?")
    print("1️⃣ -> Pull the server network cable.")
    print("2️⃣ -> Run an IP trace to find the hacker's location.")
    print("3️⃣ -> Deploy a honeypot to distract the attacker.")
    
    player_input = input("\nEnter your choice (1, 2, or 3): ").strip()
    
    if player_input == "1":
        print(f"\n[{GREEN}!{RESET}] {GREEN}SUCCESS: You isolated the server! The database is safe.{RESET}")
        security_score += 20
        log_incident("FIRST CHOICE - OPTION 1", "SUCCESS: Isolated server from network layer.")
        return False  
    elif player_input == "2":
        print(f"\n[{RED}X{RESET}] {RED}CRITICAL ERROR: The attacker used a spoofed IP. Game Over.{RESET}")
        system_integrity = 0
        security_score -= 30
        log_incident("FIRST CHOICE - OPTION 2", "CRITICAL ERROR: IP Spoof bypass resulted in breach.")
        return True   
    
    elif player_input == "3":
        log_incident("FIRST CHOICE - OPTION 3", "PROGRESSION: Honeypot deployed, diverting attacker.")
        return honeypot_phase()
            
    else:
        print(f"\n[{RED}?{RESET}] {RED}INVALID CHOICE: In your panic, you froze. Game Over.{RESET}")
        system_integrity = 0
        log_incident("FIRST CHOICE - INVALID", "CRITICAL ERROR: Analyst panic timeout.")
        return True

# --- ENGINE INTERFACE INITIALIZATION ---
# Day 7: Check if the user appended '--dev' when launching the file
if len(sys.argv) > 1 and sys.argv[1] == "--dev":
    print_developer_logs()
    sys.exit()  # Cleanly exits the tool after printing logs without launching the game

# Otherwise, boot standard game operations
playing = True
load_highest_score()

while playing == True:
    game_intro()
    should_restart = first_choice() 
    
    if should_restart == True:
        save_highest_score(security_score)
        log_incident("SESSION END", f"Defeat condition met. Final Score: {security_score}")
        display_status() 
        
        retry = input(f"\n🔄 {RED}You lost! Do you want to try again? (y/n): {RESET}").strip().lower()
        if retry == "y":
            print("\nRebooting systems... hang tight!\n")
            security_score = 100
            system_integrity = 100
            time.sleep(1.5)
        else:
            print("\nThanks for playing! Goodbye.")
            playing = False 
            
    else:
        save_highest_score(security_score)
        log_incident("SESSION END", f"Victory condition met. Final Score: {security_score}")
        display_status() 
        
        print(f"\n🏆 {GREEN}{BOLD}SYSTEM SECURED: You successfully defended the enterprise network!{RESET}")
        
        next_session = input(f"{CYAN}Do you want to start a new mission? (y/n): {RESET}").strip().lower()
        if next_session == "y":
            print("\nLoading next incident profile...\n")
            security_score = 100
            system_integrity = 100
            time.sleep(2) 
        else:
            print(f"\n{GREEN}Log-off sequence initiated. Exceptional work tonight, Operator. Goodbye!{RESET}")
            playing = False