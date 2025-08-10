import matplotlib.pyplot as plt
from logic import get_tot_inc, get_tot_exp

colors = ['#a3d2ca', '#f7d9d9', '#d5cfe1']

def show_charts():
    income = get_tot_inc()
    expense = get_tot_exp()
    labels = ['Income', 'Expense']
    values = [income, expense]

    fig, axs = plt.subplots(1, 3, figsize=(15,5))

    axs[0].bar(labels, values, color=colors[:2])
    axs[0].set_title('Income vs Expense')

    axs[1].pie(values, labels=labels, autopct='%1.1f%%', startangle=90, colors=colors[:2])
    axs[1].set_title('Income vs Expense Distribution')

    wedges, texts, autotexts = axs[2].pie(values, labels = labels, autopct='%1.1f%%',colors = colors[:2], startangle=90,wedgeprops= dict(width=0.4))
    
    axs[2].set_title('Income vs Expense Donut Chart')

    plt.show()