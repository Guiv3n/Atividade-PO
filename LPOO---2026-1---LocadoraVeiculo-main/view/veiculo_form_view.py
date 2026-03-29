import tkinter as tk
from tkinter import ttk, messagebox
from model.veiculo import VeiculoFactory, Categoria

class VeiculoFormView(tk.Toplevel):
    def __init__(self, parent, lista_veiculos, callback_atualizar):
        super().__init__(parent)
        self.lista_veiculos = lista_veiculos
        self.callback_atualizar = callback_atualizar
        self.title("Cadastro de Veículo")
        self.geometry("350x400")
        self.grab_set() # Bloqueia a janela de trás até fechar esta

        # Widgets de entrada 
        tk.Label(self, text="Placa:").pack(pady=5)
        self.ent_placa = tk.Entry(self)
        self.ent_placa.pack()

        tk.Label(self, text="Tipo:").pack(pady=5)
        self.cb_tipo = ttk.Combobox(self, values=["Carro", "Motorhome"], state="readonly")
        self.cb_tipo.pack()

        tk.Label(self, text="Categoria:").pack(pady=5)
        self.cb_cat = ttk.Combobox(self, values=["ECONOMICO", "EXECUTIVO"], state="readonly")
        self.cb_cat.pack()

        tk.Label(self, text="Taxa Diária:").pack(pady=5)
        self.ent_taxa = tk.Entry(self)
        self.ent_taxa.pack()

        tk.Button(self, text="Salvar", command=self.salvar_veiculo).pack(pady=20)

    def salvar_veiculo(self):
        try:
            # Captura dados 
            placa = self.ent_placa.get()
            tipo = self.cb_tipo.get()
            cat_str = self.cb_cat.get()
            taxa = float(self.ent_taxa.get()) # Valida número [cite: 90, 130]

            cat_enum = Categoria.ECONOMICO if cat_str == "ECONOMICO" else Categoria.EXECUTIVO
            
            # Instancia via Model (Factory)
            novo = VeiculoFactory.criar_veiculo(tipo, placa, cat_enum, taxa)
            
            self.lista_veiculos.append(novo)
            self.callback_atualizar() # Atualiza a tabela principal 
            self.destroy() # Fecha formulário 
            messagebox.showinfo("Sucesso", "Veículo cadastrado com sucesso!")

        except ValueError:
            messagebox.showerror("Erro", "A taxa diária deve ser um valor numérico!")
        except Exception as e:
            # Captura PlacaInvalidaError do seu Model!
            messagebox.showerror("Erro de Validação", str(e))