import tkinter as tk
from view.veiculo_list_view import VeiculoListView

if __name__ == "__main__":
    root = tk.Tk()
    
    # Esta lista simula nosso banco de dados em memória para o trabalho
    frota_veiculos = [] 
    
    # Inicia a tela principal passando a lista de veículos
    app = VeiculoListView(root, frota_veiculos)
    
    root.mainloop() # Mantém a janela aberta escutando eventos [cite: 225]