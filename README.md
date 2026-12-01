<img src="images/cover.png" alt="IoT Security Project: a Kali Linux laptop attacking a smart bulb and a router" width="700">

# NSLC IoT Security Project

At the National Student Leadership Conference (NSLC) Cybersecurity program at Johns Hopkins University, I led a team called **The Question Axers** through an Internet of Things (IoT) security project. We tested how two connected devices could be attacked: a **Yeelight smart bulb** and a **MikroTik router**. By the end, we could control the bulb from our attack machine and we had cracked the router's admin login.

| | |
|---|---|
| **Program** | NSLC Cybersecurity, Johns Hopkins University |
| **When** | Summer 2024 |
| **My role** | Team lead and researcher |
| **Team** | 8 students, "The Question Axers" |
| **Targets** | Yeelight W3 smart bulb, MikroTik RB2011 router |
| **Tools** | Kali Linux, Nmap, Hydra, Python (`yeelight` library) |

## Goals
- Learn how the Internet of Things works and why connected devices can be risky
- Practice hands-on technical skills and penetration testing
- Think like an attacker (red teaming) and like a cybersecurity professional at the same time

## My role
- **Led the team.** I split up the work, kept everyone on track, and made sure we finished on time.
- **Did the research.** I looked into how each device worked and how attackers go after it: default passwords, brute-force logins, weak authentication, and Wi-Fi passwords leaking through the bulb's app. That research guided what the team tested.
- **Built the slides and helped present** our results, including what worked, what didn't, and how we would improve.

The team ran the scans, the brute-force test, and wrote the Python script together.

## Lab setup

<img src="images/lab-setup.png" alt="Lab setup: a Kali Linux VM attacking a Yeelight smart bulb and a MikroTik router" width="800">

We used a **Kali Linux virtual machine** as the attacker. Running everything inside a VM let us practice attacks without risking damage to our own computers. Both targets were lab devices.

## Research: what could go wrong?

| Device | What it is | Known weak spots we researched |
|---|---|---|
| **Yeelight Smart Bulb W3** | RGB smart bulb that works with Google Assistant and Amazon Alexa and can sync to music and games | Wi-Fi passwords can be stolen from the bulb's app, the bulb doesn't check who is sending it commands, brute-force attacks |
| **MikroTik RouterBOARD RB2011** | Low-cost, multi-port router that runs RouterOS (routing, hotspot, firewall) | Default username, password, and IP address make it easy to brute force, a privilege escalation issue, and attacks that are hard to detect |

## How we did it

<img src="images/attack-workflow.png" alt="Attack workflow: research, find the target, attack, result for both the smart bulb and the router" width="800">

### Attack 1: taking over the smart bulb

**Find it.** The Yeelight phone app showed the bulb's IP address on the network. The app's **LAN Control** setting was turned on, which means any device on the same network can send the bulb commands.

<img src="images/yeelight-app.jpg" alt="Yeelight app screens: LAN Control turned on, the device menu, and the bulb's network info with the IP address" width="600">

*Yeelight app: LAN Control turned on (left), the app menu (middle), and the bulb's network info with its IP address (right). Account ID, Wi-Fi name, and MAC address are blacked out.*

**Control it.** We wrote a Python script, [`scripts/bulb.py`](scripts/bulb.py), that uses the `yeelight` library to connect straight to the bulb's IP address. It gives you a small text menu:

| Command | What it does |
|---|---|
| `bulbControl` | Turn the bulb on (`1`) or off (`0`) |
| `toggle` | Flip the bulb on or off |
| `setColor` | Set any color with red, green, and blue values (0 to 255) |
| `setBrightness` | Set brightness as a percent |
| `help` / `exit` | Show the commands / quit |

<img src="images/bulb-script-1.jpg" alt="bulb.py in the nano editor, part 1" width="420"> <img src="images/bulb-script-2.jpg" alt="bulb.py in the nano editor, part 2" width="420">

**Result:** full control of the bulb from Kali. The script never has to log in or give a password, because the bulb trusts any command sent to it on the local network.

### Attack 2: cracking the router's admin login

**Find it.** Unlike the bulb, we had no app that showed the router's address, so we scanned the lab network with **Nmap** to find devices and the services they were running.

```bash
nmap 192.168.88.234 -sV -sC -A
```

| Flag | Meaning |
|---|---|
| `-sV` | Detect the version of each service |
| `-sC` | Run Nmap's default scripts for extra details |
| `-A` | Aggressive scan: OS detection, versions, scripts, and traceroute |

<img src="images/nmap-scan.jpg" alt="Nmap service scan output from the lab network" width="650">

*Nmap 7.94 service scan from the lab network. Scanning showed us which hosts and services were on the `192.168.88.x` network.*

**Attack it.** The router sits at `192.168.88.1` and had FTP open on port 21. We used **Hydra** to brute-force the FTP login for the `admin` account, using the `rockyou.txt` wordlist (about 14.3 million real leaked passwords).

```bash
hydra -l admin -P /usr/share/wordlists/rockyou.txt ftp://192.168.88.1
```

| Flag | Meaning |
|---|---|
| `-l admin` | Try one username: `admin` |
| `-P rockyou.txt` | Try every password in this list |
| `ftp://192.168.88.1` | Attack the FTP service on the router |

<img src="images/hydra-brute-force.jpg" alt="Hydra finds a valid admin password for the router's FTP login" width="750">

*Hydra found a valid admin password. I blacked out the password here.*

**Result:** Hydra found the admin password in about **18 seconds** (started 11:21:08, finished 11:21:26). That gave us control over the router.

## Results

| Target | What we tried | Outcome |
|---|---|---|
| Smart bulb | Found its IP in the app, then sent commands with a Python script | Turned it on and off, changed its color and brightness |
| Router | Nmap scan, then Hydra brute force on FTP | Found the admin login and got control of the router |

Our takeaway: the tools (Kali, Nmap, Hydra, and the devices themselves) were very effective. Nmap found what we couldn't see directly, and Hydra turned a weak password into full admin access.

## Challenges
- **The router's name changed without us knowing.** We weren't told about the change, so for a while our commands were pointing at the wrong place. We figured it out and kept going.
- We agreed as a group that the project was difficult but doable. With teamwork and the resources we had, we finished the task we were given.

## What I would do next
- Make the Python script friendlier: a cleaner menu, a display of the bulb's current settings, and smoother color transitions like a fade effect.

## Why this project matters to me
This is the program that made me choose cybersecurity. It showed me that even a light bulb can be a way into a network, and it taught me how attackers and defenders both think.

## How to defend against this
The point of the project was to learn how to protect devices, not just attack them. From what we found:

- **Change default logins.** The router fell because it kept a default-style admin account with a weak password. Strong, unique passwords stop brute-force attacks like ours.
- **Turn off features you don't need.** The bulb's LAN Control let anyone on the network command it. If you don't need it, turn it off.
- **Keep IoT devices on a separate network.** A guest or IoT Wi-Fi keeps a hacked bulb away from your real computers and files.
- **Keep firmware updated.** Many of the weak spots we researched are fixed in updates.

## Note
This was a supervised school lab. Every device was part of the program's lab and we had permission to test it. Only test devices you own or are allowed to test.

---
*Sanitized version. My teammates' names and private network details (account IDs, MAC addresses, the cracked password) have been removed.*
