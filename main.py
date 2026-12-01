
import discord
from discord.ext import commands
import json
import os

TOKEN = os.getenv("MTU3NjIzNTg4NTgyNDA1NzQxNA.GcG7Ao.hBcx8RfUFzXSFbl5YN3nzu0dzYbv68Lbi1O9sU")
BALANCES_FILE = "balances.json"

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)


def load_balances():
    if os.path.exists(BALANCES_FILE):
        with open(BALANCES_FILE, "r") as file:
            return json.load(file)
    return {}


balances = load_balances()


def save_balances():
    with open(BALANCES_FILE, "w") as file:
        json.dump(balances, file, indent=4)


class BitcoinButton(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(
        label="+0.0001 Bitcoin",
        style=discord.ButtonStyle.primary,
        custom_id="bitcoin_add"
    )
    async def add_bitcoin(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button
    ):
        user_id = str(interaction.user.id)

        balances[user_id] = balances.get(user_id, 0) + 1
        save_balances()

        btc_balance = balances[user_id] / 10000

        await interaction.response.send_message(
            f"Ваш баланс: **{btc_balance:.4f} BTC**",
            ephemeral=True
        )


@bot.event
async def on_ready():
    bot.add_view(BitcoinButton())
    print(f"Бот запущен: {bot.user}")


@bot.command()
async def bitcoin(ctx):
    await ctx.send(
        "Нажми кнопку, чтобы получить Bitcoin!",
        view=BitcoinButton()
    )


if TOKEN:
    bot.run(TOKEN)
else:
    print("Ошибка: DISCORD_TOKEN не найден!")

