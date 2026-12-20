import subprocess

def open_downloads():
	"""
	Открывает официальные сайты с приложениями
	"""

	sites = {
		"Firefox": "https://www.firefox.com/en-US/thanks/", # Browser
		# "Visual Studio Code": "https://code.visualstudio.com/thank-you?dv=darwinarm64&build=stable", # IDE. Use Zed instead
		"Insomnia": "https://insomnia.rest/download/", # For HTTP requests
		"DBeaver": "https://dbeaver.io/download/", # DB Client
		# "Docker": "https://docs.docker.com/desktop/setup/install/mac-install/", # For development
		"Better Display": "https://betterdisplay.pro/", # Improve external monitors
		"Linear Mouse": "https://github.com/linearmouse/linearmouse", # Improve external mouse
		"Garage Band": "https://apps.apple.com/ge/app/garageband/id682658836?mt=12", # Music
		"Red Shield VPN": "https://redshieldvpn.com/ru/help/apps/macos/install?dl=mac", # VPN
		"Telegram": "https://desktop.telegram.org/", # Messenger
		"NVM": "https://github.com/nvm-sh/nvm", # Node version manager
		# "Rectangle": "https://github.com/rxhanson/Rectangle/releases", # Improve window manager
		"Starship": "https://github.com/starship/starship", # Improve terminal command line
		"pandoc": "https://github.com/jgm/pandoc/releases", # .md to .docx converter
		"Windows App": "https://apps.apple.com/kz/app/windows-app/id1295203466?mt=12", # Remote connection to Windows PC
		"glab": "https://gitlab.com/gitlab-org/cli/-/releases", # GitLab CLI
		"Xcode": "https://apps.apple.com/kz/app/xcode/id497799835?mt=12", # IDE For Apple development
		"Keynote: Design Presentations": "https://apps.apple.com/kz/app/keynote-design-presentations/id361285480", # .pdf .pptx .ppt
		"Numbers: Make Spreadsheets": "https://apps.apple.com/kz/app/numbers-make-spreadsheets/id361304891", # .xlsx .xls .csv
		"Pages: Create Documents": "https://apps.apple.com/kz/app/pages-create-documents/id361309726", # .docx .doc
		"Zed": "https://zed.dev/download" # Main IDE
	}

	for name, url in sites.items():
		print(f"open: {name}")
		subprocess.run(["open", url], check=True)


if (__name__ == "__main__"):
	open_downloads()