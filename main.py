
import discord
from discord.ext import commands
import json
import os

TOKEN = os.getenv("MTU3NjIzNTg4NTgyNDA1NzQxNA.GcG7Ao.hBcx8RfUFzXSFbl5YN3nzu0dzYbv68Lbi1O9sU")
BALANCES_FILE = "balances.json"

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

# Загружаем балансы
def load_balances():
    if os.path.exists(BALANCES_FILE):
        with open(BALANCES_FILE, "r") as file:
            return json.load(file)
    return {}

balances = load_balances()


def save_balances():
    with open(BALANCES_FILE, "w") as file:
        json.dump(balances, file, indent=4)


def get_balance(user_id):
    return balances.get(str(user_id), 0) / 10000


# Кнопка фарма
class BitcoinPanel(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(
        label="+0.0001 BTC",
        emoji="₿",
        style=discord.ButtonStyle.success,
        custom_id="bitcoin_farm"
    )
    async def farm(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button
    ):
        user_id = str(interaction.user.id)

        # 1 единица = 0.0001 BTC
        balances[user_id] = balances.get(user_id, 0) + 1
        save_balances()

        balance = get_balance(interaction.user.id)

        await interaction.response.send_message(
            f"⛏️ Ты получил **0.0001 BTC**!\n\n"
            f"💰 Твой баланс: **{balance:.4f} BTC**",
            ephemeral=True
        )


# Запуск и регистрация команд
class BitcoinBot(commands.Bot):
    async def setup_hook(self):
        self.add_view(BitcoinPanel())
        await self.tree.sync()


bot = BitcoinBot(command_prefix="!", intents=intents)


# Команда создания панели
@bot.tree.command(
    name="panel",
    description="Открыть панель Bitcoin-фармера"
)
async def panel(interaction: discord.Interaction):

    embed = discord.Embed(
        title="₿ Bitcoin Farmer",
        description=(
            "Добро пожаловать в Bitcoin Farmer!\n\n"
            "⛏️ Нажимай на кнопку ниже, чтобы фармить Bitcoin.\n\n"
            "💰 **Награда за нажатие:** 0.0001 BTC\n"
            "👤 Баланс у каждого игрока свой!"
        ),
        color=discord.Color.gold()
    )

    embed.set_footer(text="Bitcoin Farmer • Игровая валюта")

    await interaction.response.send_message(
        embed=embed,
        view=BitcoinPanel()
    )


if TOKEN:
    bot.run(TOKEN)
else:
    print("ОШИБКА: DISCORD_TOKEN не найден!")
