tipoJogada = ["Quartzo", "Pergaminho", "Podadeira"]
Jogador1 = []
JogadorHumano = []
Jogador2 = []
JogadorPC=[]
VencedoresA=[]
VencedoresB=[]
placar=[0,0,0,0]
decisao = 0
NumeroPartidaPC = 0
NumeroPartidaJogador = 0
jogo = True
import random
import os
clear = lambda:os.system('cls')
def escolherJogada(numero,vetorS):
    for contador in range(1,4,1):
        if numero == contador:
            escolhaJ = vetorS[contador-1]
            return escolhaJ
def AcharIndice(Partida,vectorJogador,vectorTipo):
    for contador in range(len(vectorTipo)):
        if vectorJogador[Partida] == vectorTipo[contador]:
            return contador
def compararJogada(partida,indiceJogador1,indiceJogador2,vetorTipoJogada):
    if indiceJogador1 != indiceJogador2 and indiceJogador1+indiceJogador2==1:
        return vetorTipoJogada[1]
    elif indiceJogador1 != indiceJogador2 and indiceJogador1+indiceJogador2==2:
        return vetorTipoJogada[0]
    elif indiceJogador1 != indiceJogador2 and indiceJogador1+indiceJogador2==3:
        return vetorTipoJogada[2]
    else:
        return vetorTipoJogada[indiceJogador1]
def DefinirVencedor(partida,tipoString,vetorJogador1,vetorJogador2,md):
    vencedorPartida = ""
    if vetorJogador1[partida] == tipoString and vetorJogador2[partida]==tipoString:
        vencedorPartida = "Empate"
        return vencedorPartida
    elif vetorJogador1[partida] == tipoString and vetorJogador2[partida]!=tipoString:
        vencedorPartida = "Jogador 1"
        return vencedorPartida
    else:
        if md==1:
            vencedorPartida = "Jogador 2"
            return vencedorPartida
        else:
            vencedorPartida = "Jogador PC"
            return vencedorPartida
def escolherModoDeJogo(Numero):
    while(Numero!=1 and Numero !=2):
        if Numero ==1:
            return 1
        if Numero ==2:
            return 2
def GerarJogada():
    numero = random.randrange(1,4,1)
    return numero
def MenuEscolhaJogador(jogador):
    numero = 0
    while(numero!=1 and numero !=2 and numero!=3):
        print("Vez de Jogador  " + jogador)
        print("Digite:")
        print("1 - Quartzo")
        print("2 - Pergaminho")
        print("3 - Podadeira")
        numero = int(input())
        clear()
    return numero
def IncluirNoVetor(valor,vetorJogador,vetorTipo):
    vetorJogador.append(escolherJogada(valor,vetorTipo))
def Vencer(PartidaNumero,vetorJogador1,vetorJogador2,vetorTipo,Md):
 tipoGanhador = compararJogada(PartidaNumero,AcharIndice(PartidaNumero,vetorJogador1,vetorTipo),AcharIndice(PartidaNumero,vetorJogador2,vetorTipo),vetorTipo)
 if Md==1:
     VencedoresA.append(DefinirVencedor(PartidaNumero,tipoGanhador,vetorJogador1,vetorJogador2,Md))
 if Md==2:
     VencedoresB.append(DefinirVencedor(PartidaNumero,tipoGanhador,vetorJogador1,vetorJogador2,Md))
def SairJogo(valor):
        print("")
        print("")
        print("Pressione Enter para jogar novamente")
        print("Sair do Jogo - Pressione 1")
        sair=input()
        if sair=="1":
            return 0
        else:
            return valor
def Pontuar(vence,plac,Md,numeroP):
        if vence[numeroP]== "Jogador 1" and Md==1:
            plac[0]+=2
        if vence[numeroP]== "Jogador 2" and Md==1:
            plac[1]+=2
        elif vence[numeroP]=="Jogador 1" and Md ==2:
            plac[2]+=2
        elif vence[numeroP] =="Jogador PC" and Md ==2:
            plac[3]+=2
        elif vence[numeroP] =="Empate" and Md ==1:
            plac[0]+=1
            plac[1]+=1
        elif vence[numeroP]=="Empate" and Md==2:
            plac[2]+=1
            plac[3]+=1
while(jogo):
    print("Quartzo, Pergaminho e Podadeira")
    print("Escolha o modo de jogo")
    print("")
    print("1 - Jogador X Jogador")
    print("2 - Jogador X PC")
    print("3 - Historico de jogos" )
    modo = int(input())
    clear()
    while modo ==1:
        for contador in range(1,3,1):
            decisao =MenuEscolhaJogador(str(contador))
            if contador == 1:
                IncluirNoVetor(decisao,Jogador1,tipoJogada)
            elif contador == 2:
                IncluirNoVetor(decisao,Jogador2,tipoJogada)
        Vencer(NumeroPartidaJogador,Jogador1,Jogador2,tipoJogada,modo)
        print("Jogador 1:" + Jogador1[NumeroPartidaJogador]+"   X  "+"Jogador 2:" + Jogador2[NumeroPartidaJogador])
        print("Ganhador:" + VencedoresA[NumeroPartidaJogador])
        modo = SairJogo(modo)
        Pontuar(VencedoresA,placar,modo,NumeroPartidaJogador)
        NumeroPartidaJogador+=1
        clear()
    while modo ==2:
        decisao = MenuEscolhaJogador("1")
        IncluirNoVetor(decisao,JogadorHumano,tipoJogada)
        decisao =GerarJogada()
        IncluirNoVetor(decisao,JogadorPC,tipoJogada)
        Vencer(NumeroPartidaPC,JogadorHumano,JogadorPC,tipoJogada,modo)
        print("Jogador 1:" + JogadorHumano[NumeroPartidaPC]+"   X  "+"Jogador PC:" + JogadorPC[NumeroPartidaPC])
        print("Ganhador:" + VencedoresB[NumeroPartidaPC])
        modo = SairJogo(modo)
        Pontuar(VencedoresB,placar,modo,NumeroPartidaPC)
        NumeroPartidaPC+=1
        clear()
    while modo==3:
        print("JOGADOR X JOGADOR")
        print("-------")
        print("Jogador1:",placar[0],"pontos","Jogador2:",placar[1],"pontos")
        print("-------")
        if NumeroPartidaJogador != 0:
            for contador in range(len(VencedoresA)):
                print("Partida ",contador,"|Ganhador : " + VencedoresA[contador])
                print("Jogador 1:" + Jogador1[contador]+"   X  "+"Jogador 2:" + Jogador2[contador])  
                print("") 
        else:
            print("JOGADOR X PC")
            print("-------")
            print("Jogador:",placar[2],"pontos","PC:",placar[3],"pontos")
            print("-------")
            if NumeroPartidaPC != 0:
                for contador in range(len(VencedoresB)):
                    print("Partida ", contador,"|Ganhador:" + VencedoresB[contador])
                    print("Jogador:" + JogadorHumano[contador]+"   X  "+"Jogador 2:" + JogadorPC[contador])
                    print("") 
            else:
                print("-------")
        cont = input("Pressione Enter para continuar")
        modo=0
        clear()
