from modelos.restaurante import Restaurante 

restaurante_praca = Restaurante('Praça', 'caseira')
restaurante_praca.receber_avaliacao('João', 5, 'Ótimo atendimento e comida deliciosa!')
restaurante_praca.receber_avaliacao('Maria', 1, 'Comida saborosa, mas o atendimento poderia ser melhor.')




restaurante_watashi = Restaurante('japa', 'japonesa')



restaurante_pizza = Restaurante('Pizza', 'italiana')

restaurante_watashi.altera_estado()


def main():
    Restaurante.listar_restaurantes()

if __name__ == '__main__':
    main()