#!/usr/bin/env python3
"""
AI IT Assistant - Intelligent technical support powered by LLMs
Author: x0VIER
"""

import os
import sys
from typing import Optional
from datetime import datetime

try:
    from rich.console import Console
    from rich.panel import Panel
    from rich.markdown import Markdown
    from rich.prompt import Prompt
except ImportError:
    print("Installing required packages...")
    os.system(f"{sys.executable} -m pip install rich openai -q")
    from rich.console import Console
    from rich.panel import Panel
    from rich.markdown import Markdown
    from rich.prompt import Prompt

console = Console()

class ITAssistant:
    """AI-powered IT support assistant"""
    
    def __init__(self):
        self.console = console
        self.conversation_history = []
        self.system_prompt = """You are an expert IT support specialist and system administrator with deep knowledge in:
        - Windows Server and Active Directory
        - Linux system administration
        - Network troubleshooting and security
        - PowerShell and Bash scripting
        - Python automation
        - Cybersecurity best practices
        
        Provide clear, actionable solutions with code examples when appropriate.
        Always prioritize security and best practices in your recommendations."""
        
    def display_welcome(self):
        """Display welcome message"""
        welcome_text = """
# 🤖 AI IT Assistant

Welcome! I'm your intelligent IT support assistant.

**I can help with:**
- Troubleshooting Windows, Linux, and network issues
- Generating PowerShell, Bash, and Python scripts
- Active Directory management
- Security recommendations
- System automation

**Commands:**
- Type your question or issue
- Type 'exit' or 'quit' to end session
- Type 'clear' to clear conversation history
        """
        self.console.print(Panel(Markdown(welcome_text), border_style="blue"))
    
    def simulate_response(self, user_input: str) -> str:
        """Simulate AI response (in production, this would call an LLM API)"""
        
        # Simulated intelligent responses based on keywords
        user_lower = user_input.lower()
        
        if "powershell" in user_lower or "script" in user_lower:
            return """Here's a PowerShell script example for your task:

```powershell
# IT Automation Script
# Author: AI IT Assistant

# Get system information
$computerInfo = Get-ComputerInfo

# Display key metrics
Write-Host "Computer Name: $($computerInfo.CsName)" -ForegroundColor Cyan
Write-Host "OS Version: $($computerInfo.WindowsVersion)" -ForegroundColor Cyan
Write-Host "Last Boot: $($computerInfo.OsLastBootUpTime)" -ForegroundColor Cyan

# Check disk space
Get-PSDrive -PSProvider FileSystem | Where-Object {$_.Used -gt 0} | 
    Select-Object Name, @{Name="Used(GB)";Expression={[math]::Round($_.Used/1GB,2)}},
                       @{Name="Free(GB)";Expression={[math]::Round($_.Free/1GB,2)}}
```

This script provides system diagnostics. Would you like me to customize it for your specific needs?"""
        
        elif "network" in user_lower or "connectivity" in user_lower:
            return """Let's troubleshoot your network issue systematically:

**Step 1: Check Physical Connectivity**
```bash
# Test network interface status
ip link show
# or on Windows
ipconfig /all
```

**Step 2: Test DNS Resolution**
```bash
nslookup google.com
# or
dig google.com
```

**Step 3: Check Routing**
```bash
traceroute google.com
# or on Windows
tracert google.com
```

**Step 4: Verify Firewall Rules**
```bash
# Linux
sudo iptables -L -n
# Windows
netsh advfirewall show allprofiles
```

What specific symptoms are you experiencing?"""
        
        elif "active directory" in user_lower or "ad" in user_lower:
            return """Here are common Active Directory management tasks:

**User Management:**
```powershell
# Create new user
New-ADUser -Name "John Doe" -GivenName "John" -Surname "Doe" `
           -SamAccountName "jdoe" -UserPrincipalName "jdoe@domain.com" `
           -Path "OU=Users,DC=domain,DC=com" -AccountPassword (ConvertTo-SecureString "P@ssw0rd" -AsPlainText -Force) `
           -Enabled $true

# Get user info
Get-ADUser -Identity jdoe -Properties *

# Add user to group
Add-ADGroupMember -Identity "IT Support" -Members jdoe
```

**Group Policy:**
```powershell
# Force GP update
gpupdate /force

# View applied policies
gpresult /r
```

What specific AD task do you need help with?"""
        
        elif "linux" in user_lower or "ubuntu" in user_lower:
            return """Here are essential Linux administration commands:

**System Monitoring:**
```bash
# Check system resources
htop
# or
top

# Disk usage
df -h
du -sh /*

# Memory usage
free -h

# System logs
journalctl -xe
tail -f /var/log/syslog
```

**User Management:**
```bash
# Add user
sudo useradd -m -s /bin/bash username
sudo passwd username

# Add to sudo group
sudo usermod -aG sudo username

# List users
cat /etc/passwd
```

**Service Management:**
```bash
# Check service status
sudo systemctl status servicename

# Start/stop/restart service
sudo systemctl start servicename
sudo systemctl stop servicename
sudo systemctl restart servicename

# Enable service at boot
sudo systemctl enable servicename
```

What specific Linux task are you working on?"""
        
        elif "security" in user_lower or "vulnerability" in user_lower:
            return """Security best practices and recommendations:

**1. System Hardening:**
- Keep systems updated with latest patches
- Disable unnecessary services
- Implement least privilege principle
- Use strong password policies

**2. Network Security:**
```bash
# Scan for open ports
nmap -sV localhost

# Check firewall status
sudo ufw status
# or
sudo firewall-cmd --list-all
```

**3. Log Monitoring:**
```bash
# Monitor failed login attempts
sudo grep "Failed password" /var/log/auth.log

# Check for suspicious activity
sudo last -f /var/log/wtmp
```

**4. Encryption:**
- Use HTTPS for web traffic
- Encrypt sensitive data at rest
- Implement VPN for remote access

Would you like specific guidance on any of these areas?"""
        
        else:
            return f"""I understand you're asking about: "{user_input}"

I can help you with:
1. **Troubleshooting** - Diagnose and fix technical issues
2. **Script Generation** - Create PowerShell, Bash, or Python scripts
3. **Best Practices** - Security and configuration recommendations
4. **Documentation** - Generate technical documentation

Could you provide more details about what you need? For example:
- What system are you working with? (Windows/Linux/Network)
- What is the specific issue or task?
- Any error messages you're seeing?

This will help me provide a more targeted solution."""
    
    def run(self):
        """Main conversation loop"""
        self.display_welcome()
        
        while True:
            try:
                # Get user input
                user_input = Prompt.ask("\n[bold cyan]You[/bold cyan]")
                
                if user_input.lower() in ['exit', 'quit', 'q']:
                    self.console.print("\n[bold green]Thank you for using AI IT Assistant! Stay secure! 🔒[/bold green]\n")
                    break
                
                if user_input.lower() == 'clear':
                    self.conversation_history = []
                    self.console.clear()
                    self.display_welcome()
                    continue
                
                if not user_input.strip():
                    continue
                
                # Add to history
                self.conversation_history.append({"role": "user", "content": user_input})
                
                # Get response (simulated)
                with self.console.status("[bold green]Thinking...", spinner="dots"):
                    response = self.simulate_response(user_input)
                
                # Display response
                self.console.print("\n[bold green]AI Assistant:[/bold green]")
                self.console.print(Panel(Markdown(response), border_style="green"))
                
                # Add to history
                self.conversation_history.append({"role": "assistant", "content": response})
                
            except KeyboardInterrupt:
                self.console.print("\n\n[yellow]Session interrupted. Type 'exit' to quit properly.[/yellow]")
                continue
            except Exception as e:
                self.console.print(f"\n[bold red]Error: {str(e)}[/bold red]")

def main():
    """Entry point"""
    assistant = ITAssistant()
    assistant.run()

if __name__ == "__main__":
    main()
