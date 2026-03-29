import tkinter as tk
from tkinter import ttk, messagebox
from .veiculo_form_view import VeiculoFormView

class VeiculoListView:
    def __init__(self, root, lista_veiculos):
        self.root = root
        self.lista_veiculos = lista_veiculos
        self.root.title("Locadora Be8 - Painel de Veículos")
        self.root.geometry("700x450")

        # Componente Treeview (Tabela) [cite: 71, 111]
        self.tree = ttk.Treeview(self.root, columns=("Placa", "Tipo", "Categoria", "Taxa"), show="headings")
        self.tree.heading("Placa", text="Placa")
        self.tree.heading("Tipo", text="Tipo")
        self.tree.heading("Categoria", text="Categoria")
        self.tree.heading("Taxa", text="Taxa Diária")
        self.tree.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        # Frame de rodapé para os botões [cite: 72, 112]
        frame_botoes = tk.Frame(self.root)
        frame_botoes.pack(pady=15)

        tk.Button(frame_botoes, text="Novo", command=self.abrir_formulario).pack(side=tk.LEFT, padx=10)
        tk.Button(frame_botoes, text="Ver Informações", command=self.ver_detalhes).pack(side=tk.LEFT, padx=10)
        tk.Button(frame_botoes, text="Remover", command=self.remover).pack(side=tk.LEFT, padx=10)

    def atualizar_tabela(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for v in self.lista_veiculos:
            tipo = v.__class__.__name__
            self.tree.insert("", tk.END, values=(v.placa, tipo, v.categoria.name, f"R$ {v.taxa_diaria:.2f}"))

    def abrir_formulario(self):
        # Abre a segunda tela usando Toplevel [cite: 79, 119]
        VeiculoFormView(self.root, self.lista_veiculos, self.atualizar_tabela)

    def ver_detalhes(self):
        selecionado = self.tree.selection()
        if not selecionado:
            messagebox.showwarning("Aviso", "Selecione um veículo na tabela!")
            return
        
        item = self.tree.item(selecionado)
        placa = item['values'][0]
        veiculo = next((v for v in self.lista_veiculos if v.placa == placa), None)
        
        if veiculo:
            # Invoca messagebox com os dados [cite: 74, 114]
            resumo = f"Veículo: {veiculo.__class__.__name__}\nPlaca: {veiculo.placa}\nSeguro: R$ {veiculo.valor_seguro}"
            messagebox.showinfo("Informações do Veículo", resumo)

    def remover(self):
        selecionado = self.tree.selection()
        if not selecionado: return
        
        item = self.tree.item(selecionado)
        placa = item['values'][0]
        
        # Remove do "banco de dados" em memória [cite: 75, 115]
        self.lista_veiculos[:] = [v for v in self.lista_veiculos if v.placa != placa]
        self.atualizar_tabela()