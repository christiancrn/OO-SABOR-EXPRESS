class Restaurante:
    restaurantes = []
    def __init__(self, _nome, _categoria, ):
        self.nome = _nome.title()
        self.categoria = _categoria.upper()
        self._ativo = False
        Restaurante.restaurantes.append(self)

    def __str__ (self):
        return f'Restaurante: {self.nome} - Categoria: {self.categoria} - Ativo: {self.ativo}' 
     
    @classmethod
    def listar_restaurantes(cls):
        for restaurante in cls.restaurantes:
            print(f'Restaurante: {restaurante.nome} - Categoria: {restaurante.categoria} - Ativo: {restaurante.ativo}')   

    @property
    def ativo(self):
        return 'Ativado' if self._ativo else 'Inativo'
    
    def alteraestado(self):
        self._ativo = not self._ativo       


restaurante_praca = Restaurante('Praça', 'caseira')
restaurante_praca.alteraestado()
restaurante_pizza = Restaurante('Pizza', 'italiana')

Restaurante.listar_restaurantes()
