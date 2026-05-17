from dao.veiculo_dao import VeiculoDAO
from model.veiculo import *

class VeiculoController:
    def __init__(self):
        self.veiculo_dao = VeiculoDAO()
        
    def salvar_veiculo(self, placa: str, tipo_str: str, categoria_str: str, taxa_str: str):
        if not placa or not tipo_str or not categoria_str or not taxa_str:
            return False, "Preencha todos os campos"
        
        try:
            taxa_num = float(taxa_str.replace(',', '.'))
            if taxa_num <= 0:
                return False, "A taxa diária deve ser um valor positivo"
            
            veiculo_existente = self.veiculo_dao.buscar_por_placa(placa)
            if veiculo_existente:
                return False, f"Veiculo com placa {placa} já está cadastrado"
            
            # =============
            # Alteração 1: Tratamento de string para o Enum Categoria (Salvar)
            # Limpa espaços e força maiúsculas na string recebida para casar perfeitamente com as chaves do Enum, evitando erros de KeyError.
            # =============
            categoria_limpa = str(categoria_str).strip().upper()
            categoria_enum = Categoria[categoria_limpa]
            
            # =============
            # Alteração 2: Instanciação desacoplada via Factory Method (Salvar)
            # Aciona a fábrica de veículos para construir polimorficamente a subclasse correta (Carro/Motorhome) sem acoplamento rígido.
            # =============
            novo_veiculo = VeiculoFactory.criar_veiculo(tipo_str.strip().lower(), placa.upper(), 
                                                            categoria_enum, taxa_num)
        
            # =============
            # Alteração 3: Envio do objeto para persistência no Banco (Salvar)
            # Repassa a instância do modelo diretamente para o método correspondente no DAO, isolando as instruções SQL da camada de controle.
            # =============
            sucesso, msg = self.veiculo_dao.salvar(novo_veiculo)
            
            return sucesso, msg

        except KeyError:
            # AJUSTE: Sincronizada a mensagem para abranger a categoria LUXO assim como na View.
            return False, "Categoria inválida. Use ECONOMICO, EXECUTIVO ou LUXO"
        except ValueError as e2:
            return False, f"Valor númerico inválido. Erro: {e2}"
        except Exception as e3:
            return False, f"Erro inesperado: {e3}"

    def listar_veiculos(self):
        try:
            return self.veiculo_dao.listar_todos()
        except Exception as e:
            print(f"Erro ao listar veículos: {e}")
            return None            
    
    def buscar_por_placa(self, placa: str):
        try:
            return self.veiculo_dao.buscar_por_placa(placa.strip().upper())
        except Exception as e:
            print(f"Erro ao buscar veículo: {e}")
            return None   
        
    def remover_veiculo(self, placa: str):
        if not placa:
            return False, "Placa não informada"
        try:
            # =============
            # Alteração 4: Deleção lógica repassada ao DAO
            # Envia o identificador único formatado para que a camada de dados realize a instrução de exclusão física no banco.
            # =============
            return self.veiculo_dao.remover(placa.strip().upper())
        except Exception as e:
            return False, f"Erro inesperado: {e}"

    def atualizar_veiculo(self, placa: str, tipo_str: str, categoria_str: str, taxa_str: str):
        if not placa or not tipo_str or not categoria_str or not taxa_str:
            return False, "Preencha todos os campos"
        
        try:
            taxa_num = float(taxa_str.replace(',', '.'))
            if taxa_num <= 0:
                return False, "A taxa diária deve ser um valor positivo"
            
            veiculo_existente = self.veiculo_dao.buscar_por_placa(placa)
            if not veiculo_existente:
                return False, f"Veiculo com placa {placa} não foi encontrado"
            
            # =============
            # Alteração 5: Tratamento de string para o Enum Categoria (Atualizar)
            # Reaplica a padronização textual da categoria vinda da edição para validação segura contra chaves inválidas.
            # =============
            categoria_limpa = str(categoria_str).strip().upper()
            categoria_enum = Categoria[categoria_limpa]
            
            # =============
            # Alteração 6: Instanciação desacoplada via Factory Method (Atualizar)
            # Solicita à Factory a reconstrução das propriedades modificadas em uma nova instância polimórfica antes de atualizar.
            # =============
            veiculo_atualizado = VeiculoFactory.criar_veiculo(tipo_str.strip().lower(), placa.upper(), 
                                                            categoria_enum, taxa_num)
        
            # =============
            # Alteração 7: Envio do objeto para atualização no Banco (Atualizar)
            # Direciona o novo modelo montado para que a camada DAO processe a cláusula UPDATE baseada na chave primária.
            # =============
            sucesso, msg = self.veiculo_dao.atualizar(veiculo_atualizado)
            
            return sucesso, msg

        except KeyError:
            return False, "Categoria inválida. Use ECONOMICO, EXECUTIVO ou LUXO"
        except ValueError as e2:
            return False, f"Valor numérico inválido. Erro: {e2}"
        except Exception as e3:
            return False, f"Erro inesperado: {e3}"