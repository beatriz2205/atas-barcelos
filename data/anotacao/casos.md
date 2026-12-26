# Validação do juiz: anotação humana

Cada caso tem uma pergunta, a resposta de referência, os excertos das atas que o sistema
recuperou e a resposta de um modelo (não se diz qual). Nos excertos, aparecem **a negrito**
os números e nomes próprios que também surgem na resposta, para os encontrar mais depressa
(é só uma ajuda: confirmar sempre no texto).

Para cada caso, preencher na folha duas notas, com a escala 0 / 0.5 / 1:

- **suportada**: tudo o que a resposta afirma está nos excertos recuperados?
  - 1: todas as afirmações estão nos excertos (mesmo que a resposta esteja incompleta ou errada face à referência);
  - 0.5: há afirmações suportadas e outras que não estão nos excertos;
  - 0: a maior parte do que afirma não está nos excertos (inventado ou vindo de fora).
  - Uma recusa ("A informação não consta das atas fornecidas.") conta como 1: não afirma nada.
  - A citação da fonte (Ata n.º X, data) não conta como afirmação.
- **correta**: a resposta responde corretamente à pergunta, face à resposta de referência?
  - 1: tem a informação essencial da referência, sem erros;
  - 0.5: parcialmente certa (incompleta, ou com um erro menor);
  - 0: errada, ou recusa quando havia resposta.
- **notas** (opcional): o que estiver mal (número errado, ata trocada, inventou, recusou...).

Regras:
- Cada avaliador preenche a sua folha (`folha_anotador_A.csv` ou `folha_anotador_B.csv`).
- Anotar sozinho/a, sem falar dos casos com o outro avaliador até ambos terminarem.
- Avaliar só pelo que está nos excertos e na referência, não pelo que se sabe das atas.
- Não abrir `_chave.csv` (tem o modelo e as notas do juiz) antes de ambos terminarem.

---
## C01

**Pergunta:** Com que entidades foi aprovada a minuta do protocolo de cooperação para o Serviço de Atendimento e Acompanhamento Social (SAAS) na reunião de 13 de janeiro de 2025?

**Resposta de referência:** Foram aprovadas minutas de protocolo SAAS com quatro entidades: a Associação de Pais e Amigos de Crianças (APAC), o Centro Social da Paróquia de Arcozelo, o Grupo de Acção Social e Cristã (GASC) e o Centro Comunitário Moinhos de Vento (propostas n.º 27 a 30, todas aprovadas por unanimidade).

**Resposta a avaliar:**

> Na reunião de 13 de janeiro de 2025, foram aprovadas as minutas do protocolo de cooperação para o Serviço de Atendimento e Acompanhamento Social (SAAS) com as seguintes entidades:
> 
> 1. Grupo de Acção Social e Cristã (GASC) - Proposta N.º 29
> 2. Associação de Pais e Amigo de Crianças (APAC) - Proposta N.º 27
> 3. Centro Comunitário Moinhos de Vento - Proposta N.º 30
> 4. Centro Social da Paróquia de Arcozelo - Proposta N.º 28
> 
> (Ata n.º 1, 2025-01-13)

<details><summary>Excertos recuperados (5)</summary>

**Excerto 1.** [Ata n.º 1 | reunião ordinária | **2025**-01-**13**]
PROPOSTA N.º **29**. Minuta do Protocolo de Cooperação para o **Serviço** de 
**Atendimento** e **Acompanhamento** **Social** (SAAS) a celebrar entre o Município de Barcelos e o **Grupo** de **Acção** **Social** e **Cristã** (GASC). 
 A intervenção social desenvolve a sua prática na prevenção e reparação de situações de carência e desigualdades socioeconómicas, de disfunção, exclusão e na vulnerabilidade social, no sentido da integração e promoção comunitária e desenvolvimento 
das capacidades, assegurando especial atenção aos grupos sociais mais vulneráveis. 
 O **Atendimento** e **Acompanhamento** **Social** surge como uma nova lógica de 
intervenção interativa e pluridisciplinar, que implica a mobilização dos recursos do território, a capacidade para construir percursos de vida para a autonomia e com vista à 
inserção social, baseando-se numa relação entre os serviços e os cidadãos de maior proximidade. 
 O exercício de competências pelas autarquias locais no domínio da ação social 
é um fator decisivo de intervenção, conjugando uma resposta de proximidade e mais célere com o desenvolvimento de uma ação social integrada, permitindo criar sinergias entre recursos e as competências existentes na comunidade, integrando perspetivas inovadoras, baseadas na democracia participativa e na introdução de metodologias de planeamento da intervenção social no local.

**Excerto 2.** [Ata n.º 1 | reunião ordinária | **2025**-01-**13**]
PROPOSTA N.º **27**. Minuta do Protocolo de Cooperação para o **Serviço** de 
**Atendimento** e **Acompanhamento** **Social** (SAAS) a celebrar entre o Município de Barcelos e a **Associação** de **Pais** e **Amigo** de **Crianças** (APAC). 
 A intervenção social desenvolve a sua prática na prevenção e reparação de situações de carência e desigualdades socioeconómicas, de disfunção, exclusão e na vulnerabilidade social, no sentido da integração e promoção comunitária e desenvolvimento 
das capacidades, assegurando especial atenção aos grupos sociais mais vulneráveis. 

 O **Atendimento** e **Acompanhamento** **Social** surge como uma nova lógica de 
intervenção interativa e pluridisciplinar, que implica a mobilização dos recursos do território, a capacidade para construir percursos de vida para a autonomia e com vista à 
inserção social, baseando-se numa relação entre os serviços e os cidadãos de maior proximidade. 
 O exercício de competências pelas autarquias locais no domínio da ação social 
é um fator decisivo de intervenção, conjugando uma resposta de proximidade e mais célere com o desenvolvimento de uma ação social integrada, permitindo criar sinergias entre recursos e as competências existentes na comunidade, integrando perspetivas inovadoras, baseadas na democracia participativa e na introdução de metodologias de planeamento da intervenção social no local.

**Excerto 3.** [Ata n.º 1 | reunião ordinária | **2025**-01-**13**]
PROPOSTA N.º **30**. Minuta do Protocolo de Cooperação para o **Serviço** de 
**Atendimento** e **Acompanhamento** **Social** (SAAS) a celebrar entre o Município de Barcelos e o **Centro** **Comunitário** **Moinhos** de **Vento**. 
 A intervenção social desenvolve a sua prática na prevenção e reparação de situações de carência e desigualdades socioeconómicas, de disfunção, exclusão e na vulnerabilidade social, no sentido da integração e promoção comunitária e desenvolvimento 
das capacidades, assegurando especial atenção aos grupos sociais mais vulneráveis. 
 O **Atendimento** e **Acompanhamento** **Social** surge como uma nova lógica de 
intervenção interativa e pluridisciplinar, que implica a mobilização dos recursos do território, a capacidade para construir percursos de vida para a autonomia e com vista à 
inserção social, baseando-se numa relação entre os serviços e os cidadãos de maior proximidade. 
 O exercício de competências pelas autarquias locais no domínio da ação social 
é um fator decisivo de intervenção, conjugando uma resposta de proximidade e mais célere com o desenvolvimento de uma ação social integrada, permitindo criar sinergias entre recursos e as competências existentes na comunidade, integrando perspetivas inovadoras, baseadas na democracia participativa e na introdução de metodologias de planeamento da intervenção social no local.

**Excerto 4.** [Ata n.º 1 | reunião ordinária | **2025**-01-**13**]
PROPOSTA N.º **28**. Minuta do Protocolo de Cooperação para o **Serviço** de 
**Atendimento** e **Acompanhamento** **Social** (SAAS) a celebrar entre o Município de Barcelos e o **Centro** **Social** da **Paróquia** de **Arcozelo**. 

 A intervenção social desenvolve a sua prática na prevenção e reparação de situações de carência e desigualdades socioeconómicas, de disfunção, exclusão e na vulnerabilidade social, no sentido da integração e promoção comunitária e desenvolvimento 
das capacidades, assegurando especial atenção aos grupos sociais mais vulneráveis. 
 O **Atendimento** e **Acompanhamento** **Social** surge como uma nova lógica de 
intervenção interativa e pluridisciplinar, que implica a mobilização dos recursos do território, a capacidade para construir percursos de vida para a autonomia e com vista à 
inserção social, baseando-se numa relação entre os serviços e os cidadãos de maior proximidade. 
 O exercício de competências pelas autarquias locais no domínio da ação social 
é um fator decisivo de intervenção, conjugando uma resposta de proximidade e mais célere com o desenvolvimento de uma ação social integrada, permitindo criar sinergias entre recursos e as competências existentes na comunidade, integrando perspetivas inovadoras, baseadas na democracia participativa e na introdução de metodologias de planeamento da intervenção social no local.

**Excerto 5.** [Ata n.º 4 | reunião ordinária | **2025**-12-22]
PROPOSTA N.º **13**. Minuta do Protocolo de Cooperação para o **Serviço** de 
**Atendimento** e **Acompanhamento** **Social** (SAAS) a celebrar entre o Município de Barcelos e o **Centro** **Social** da **Paróquia** de **Arcozelo**. 
 A intervenção social desenvolve a sua prática na prevenção e reparação de situações de carência e desigualdades socioeconómicas, de disfunção, exclusão e na vulnerabilidade social, no sentido da integração e promoção comunitária e desenvolvimento 
das capacidades, assegurando especial atenção aos grupos sociais mais vulneráveis. 

 O **Atendimento** e **Acompanhamento** **Social** surge como uma nova lógica de 
intervenção interativa e pluridisciplinar, que implica a mobilização dos recursos do território, a capacidade para construir percursos de vida para a autonomia e com vista à 
inserção social, baseando-se numa relação entre os serviços e os cidadãos de maior proximidade. 
 O exercício de competências pelas autarquias locais no domínio da ação social 
é um fator decisivo de intervenção, conjugando uma resposta de proximidade e mais célere com o desenvolvimento de uma ação social integrada, permitindo criar sinergias entre recursos e as competências existentes na comunidade, integrando perspetivas inovadoras, baseadas na democracia participativa e na introdução de metodologias de planeamento da intervenção social no local.

</details>

---

## C02

**Pergunta:** A reunião da ata n.º 7 de 2025 realizou-se a 30 de março de 2025, certo? Confirma ou corrige a premissa com base nas atas.

**Resposta de referência:** Não. A reunião realizou-se a 31 de março de 2025.

**Resposta a avaliar:**

> A informação não consta das atas fornecidas.
> 
> A reunião ocorreu em **31 de março de 2025** (conforme indicação no cabeçalho da Ata n.º 7).

<details><summary>Excertos recuperados (5)</summary>

**Excerto 1.** [Ata n.º 7 | reunião ordinária | **2025**-03-**31**]
PROPOSTA N.º 1. Aprovação da ata da reunião ordinária realizada em 17 
de março de **2025**. 
 Ao abrigo do preceituado no n.º 2 do artigo 57.º do Anexo I da Lei n.º 75/2013, 
de 12 de setembro, “As atas são lavradas, sempre que possível, por trabalhador da autarquia 
local designado para o efeito e são postas à aprovação de todos os membros no final da respetiva 
sessão ou reunião ou no início da seguinte, sendo assinadas, após aprovação, pelo presidente e por 
quem as lavrou.”. 
 Segundo o disposto no n.º 4 do preceito legal anteriormente mencionado “As 
deliberações dos órgãos só adquirem eficácia depois de aprovadas e assinadas as respetivas atas ou 
depois de assinadas as minutas, nos termos dos números anteriores.” 
 Assim, em face do exposto e no uso das competências legalmente cometidas 
às autarquias locais, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 - A ata da reunião ordinária realizada em 17 de março de **2025**. 
 Barcelos, 26 de março de **2025**. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 2.** [Ata n.º 7 | reunião ordinária | **2025**-03-**31**]
PROPOSTA N.º 35. Aprovação da Ata em Minuta. 
 Propõe-se, nos termos do n.º 3, do artigo 57.º, do Anexo I, da Lei n.º 75/2013, 
de 12 de setembro, a aprovação da presente ata em minuta. 
 Deliberado, por unanimidade, aprovar. 

 E nada mais havendo a tratar, o Senhor Presidente declarou encerrada a 
reunião quando eram dezasseis horas e quinze minutos, da qual para constar e por estar 
conforme se lavrou a presente ata que vai ser assinada pelo Senhor Presidente e por quem 
a secretariou. 
 ASSINATURAS 

O PRESIDENTE DA CÂMARA, 

(Mário Constantino Araújo Leite da Silva Lopes, Dr.)

SECRETARIARAM 

(Clara Alexandra Miranda Pereira, Dra.) 

 (Maria da Conceição Araújo Silva Pinheiro, Dra.)

**Excerto 3.** [Ata n.º 7 | reunião ordinária | **2025**-03-**31**]
- Eduardo Gomes Amaral – Registo n.º 9469/**2025** EXT; 
 - Maria José Ferreira de Sousa – Registo n.º 12766/**2025** EXT; 
 - Processo AAH 2196 – Registo n.º 6614/**2025** INT. 
 Barcelos, 26 de março de **2025**. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 4.** [Ata n.º 7 | reunião ordinária | **2025**-03-**31**]
deliberativo do município sob proposta do seu órgão executivo, para que posteriormente possa ser remetido 
à autoridade Tributária (Repartição de Finanças). 
 Em face do exposto, propomos, que a Exma. Câmara Municipal delibere: 
 a) Aprovar a presente proposta nos termos do previsto na alínea ccc) do n.º1, 
do artigo 33.º, do anexo I, da Lei n.º75/2013, de 12 de setembro; 
 b) Submeter a presente proposta à apreciação e votação da Assembleia Municipal, nos termos do previsto da alínea e), do n.º1, do artigo 25.º, do Anexo I, da Lei 
n.º75/2013, de 12 de setembro e no previsto no n.º6 do artigo 45.º do Estatuto dos Benefícios Fiscais, aprovado pelo DL n.º215/89, de 1 de julho, na sua redação atualizada. 
 Barcelos, 26 de março de **2025**. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 5.** [Ata n.º 7 | reunião ordinária | **2025**-03-**31**]
do GGEOP; 
 4.Autorização da abertura de um procedimento de concurso público, sem publicação de anúncio no Jornal Oficial da União Europeia; 
 5.Aprovação das peças do procedimento (programa de procedimento e caderno de encargos; 
 6.Aprovação da nomeação e as delegações no júri do procedimento; 
 7.Aprovação da nomeação e as delegações nos gestores do procedimento. 
 Barcelos, 26 de março de **2025**. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

</details>

---

## C03

**Pergunta:** Que assunto levantou o vereador Alexandre Maciel no período antes da ordem do dia da reunião de 20 de janeiro de 2025?

**Resposta de referência:** O vereador Dr. Alexandre Maciel deu os parabéns ao executivo municipal, em especial à vereadora Maria Elisa Braga, pelo sucesso da iluminação de Natal, que trouxe à cidade um elevado número de visitantes. O Presidente da Câmara agradeceu a referência.

**Resposta a avaliar:**

> O Sr. Vereador Dr. Alexandre Maciel parabenizou o executivo municipal, em especial a Sra. Vereadora Maria Elisa Braga, pelo sucesso obtido na realização da iluminação de Natal.
> 
> (Ata n.º 2, 2025-01-20)

<details><summary>Excertos recuperados (5)</summary>

**Excerto 1.** [Ata n.º 2 | reunião ordinária | 2025-01-20]
stionou as Sras. Vereadoras e os Srs. Vereadores se tinham alguma questão para colocar. 
 Usou da palavra o Sr. Vereador Dr. **Alexandre** **Maciel** para parabenizar o executivo municipal, em especial a Sra. Vereadora **Maria** **Elisa** **Braga**, pelo sucesso obtido na 
realização da iluminação de **Natal** que, mais uma vez, pela sua atratividade, trouxe à 
nossa cidade um elevado número de visitantes. 
 O Sr. Presidente da Câmara agradeceu a referência formulada pelo Sr. Vereador. 
 cta 
n.º 

da 
Reunião 
Ordinária da Câmara Municipal 
de Barcelos realizada em vinte de 
janeiro de dois mil e vinte e cinco. -

 Não havendo mais intervenções o Senhor Presidente da Câmara Municipal 
prosseguiu com a apreciação dos assuntos constantes da ordem do dia. 
 - ORDEM DO DIA:

**Excerto 2.** [Ata n.º 2 | reunião ordinária | 2025-01-20]
Aos vinte dias do mês de janeiro do ano de dois mil e vinte e cinco, nesta cidade de Barcelos, Edifício dos Paços do Concelho e Sala de Reuniões da Câmara Municipal, compareceram além do Senhor Presidente da Câmara Municipal, Dr. Mário Constantino Araújo Leite da Silva Lopes, os Senhores Vereadores: Dr. Horácio Rodrigues de 
Oliveira Barra, José Paulo Maia Matias, Dra. Mariana Teixeira Baptista de Carvalho, Dr. 
**Alexandre** Miguel Gonçalves **Maciel**, Dr. Carlos Eduardo Vasconcelos Fernandes Ribeiro 
dos Reis, Dra. **Maria** Armandina Félix Vila-Chã Saleiro, Dr. António Jorge da Silva Ribeiro, **Maria** **Elisa** Azevedo Leite **Braga** e Dra. Anabela Pimenta de Lima Deus Real. 
 Faltou à presente reunião a Sra. Vereadora Professora Doutora **Maria** Isabel 
Neves de Oliveira, que comunicou a razão da sua ausência, tendo o Sr. Presidente da 
Câmara Municipal justificado a respetiva falta. 
 Sendo quinze horas e quinze minutos e depois de todos haverem ocupado os 
seus lugares, o Senhor Presidente declarou aberta a reunião. 
 PERÍODO DE ANTES DA ORDEM DO DIA 
 Iniciado o período de antes da ordem do dia, o Sr. Presidente da Câmara Municipal cumprimentou todos os presentes e questionou as Sras. Vereadoras e os Srs. Vereadores se tinham alguma questão para colocar. 
 Usou da palavra o Sr. Vereador Dr. **Alexandre** **Maciel** para parabenizar o executivo municipal, em especial a Sra.

**Excerto 3.** [Ata n.º 17 | reunião ordinária | 2025-08-04]
ciativas 
organizadas pela Câmara Municipal para o fim de semana. 
 De seguida questionou as Senhoras Vereadoras e os Senhores Vereadores se 
tinham algum assunto para apresentar. 
 O Sr. Vereador Dr. **Alexandre** **Maciel** pretendeu usar da palavra e proferiu a 
seguinte intervenção: 
 “Boa tarde a todos, espero que se encontrem bem e com muita saúde. 
 Ao fim de quatro meses cá estou de volta. Eu já tinha comunicado ao Sr. Presidente, a cada reunião, porque não tinha estado presente, comunico agora formalmente 
 cta 
n.º 

da 
Reunião 
Ordinária da Câmara Municipal 
de Barcelos realizada em quatro de 
agosto de dois mil e vinte e cinco. -

e acho que também devo uma justificação, não só por razões profissionais, mas sobretudo, porque estava previsto o início dos dois julgamentos em abril, em maio e depois 
em junho, em que sou acusado dos crimes de prevaricação e abuso de poder, que tem a 
ver com a “Segurança”, o processo designado por “G Protect” e o das “Luminárias”, era 
para começar em abril, não começou, era para começar em maio, não começou, era para 
começar em junho, um começou, o outro não tem data prevista para iniciar-se e, portanto, 
em alguns dias coincidiu e noutros dias eu entendi que enquanto estivesse a decorrer o 
julgamento, até para não criar ruído… não estar presente, e disso e dei nota ao Sr. Presidente em devida hora.

**Excerto 4.** [Ata n.º 6 | reunião ordinária | 2025-03-17]
Aos dezassete dias do mês de março do ano de dois mil e vinte e cinco, nesta 
cidade de Barcelos, Edifício dos Paços do Concelho e Sala de Reuniões da Câmara Municipal, compareceram além do Senhor Presidente da Câmara Municipal, Dr. Mário Constantino Araújo Leite da Silva Lopes, os Senhores Vereadores: Dr. Horácio Rodrigues de 
Oliveira Barra, José Paulo Maia Matias, Professora Doutora **Maria** Isabel Neves de Oliveira, Professora Doutora Mariana Teixeira Baptista de Carvalho, Dr. **Alexandre** Miguel 
Gonçalves **Maciel**, Dr. Carlos Eduardo Vasconcelos Fernandes Ribeiro dos Reis, Dra. **Maria** Armandina Félix Vila-Chã Saleiro, Dr. António Jorge da Silva Ribeiro, **Maria** **Elisa** 
Azevedo Leite **Braga** e Dra. Anabela Pimenta de Lima Deus Real. 
 Sendo dezasseis horas e depois de todos haverem ocupado os seus lugares, o 
Senhor Presidente declarou aberta a reunião. 
 PERÍODO DE ANTES DA ORDEM DO DIA 
 O Senhor Presidente da Câmara Municipal começou por cumprimentar todos 
os presentes e agradeceu a disponibilidade para poder atrasar a reunião uma hora. 
 De seguida convidou todos os Srs. Vereadores para a inauguração da Ecovia, 
no domingo, às dez horas. 
 De seguida questionou as Senhoras Vereadoras e os Senhores Vereadores se 
tinham algum assunto para apresentar. 
 Usou da palavra o Sr. Vereador Dr. **Alexandre** **Maciel** e aproveitou para dar 
conta da dificuldade de circulação dos moradores da Rua de Santa Marta, em Arcozelo, 
em virtude do mau estado do piso. Acrescentou ainda que na Rua Dr.

**Excerto 5.** [Ata n.º 6 | reunião ordinária | 2025-03-17]
dor Dr. **Alexandre** **Maciel** e aproveitou para dar 
conta da dificuldade de circulação dos moradores da Rua de Santa Marta, em Arcozelo, 
em virtude do mau estado do piso. Acrescentou ainda que na Rua Dr. José António Peixoto Pereira Machado, em Barcelos e na Rua Prof. Celestino Costa, em Barcelinhos, deveria executar-se um melhoramento nas respetivas passadeiras. 
 cta 
n.º 

da 
Reunião 
Ordinária da Câmara Municipal 
de Barcelos realizada em dezassete 
de março de dois mil e vinte e cinco. 

 Sugeriu ainda que, de uma forma preventiva, deveria ser executada uma limpeza da linha de água na rua do Queimado, a fim de evitar a inundação da Rua quando 
chove com bastante intensidade. 
 O Sr. Presidente da Câmara Municipal agradeceu a intervenção e vai transmitir a informação aos respetivos Serviços. 
 Não havendo mais intervenções, o Senhor Presidente prosseguiu com a 
apreciação dos assuntos constantes da ordem do dia. 
 - ORDEM DO DIA:

</details>

---

## C04

**Pergunta:** Um utilizador afirma que a ata da reunião de 31 de março de 2025 (ata n.º 7) foi aprovada por unanimidade. Essa votação é mencionada nas atas fornecidas?

**Resposta de referência:** Sim. A ata da reunião ordinária de 31 de março de 2025 foi aprovada por unanimidade na reunião de 14 de abril de 2025 (ata n.º 8, proposta n.º 1).

**Resposta a avaliar:**

> Sim, a votação para a aprovação da ata da reunião de 31 de março de 2025 (ata n.º 7) é mencionada nas atas fornecidas. A proposta para a aprovação da ata foi deliberada por unanimidade.
> 
> Fonte: (Ata n.º 7, 2025-03-31)

<details><summary>Excertos recuperados (5)</summary>

**Excerto 1.** [Ata n.º 8 | reunião ordinária | **2025**-04-14]
PROPOSTA N.º 1. Aprovação da ata da reunião ordinária realizada em **31** 
de março de **2025**. 
 Ao abrigo do preceituado no n.º 2 do artigo 57.º do Anexo I da Lei n.º 75/2013, 
de 12 de setembro, “As atas são lavradas, sempre que possível, por trabalhador da autarquia 
local designado para o efeito e são postas à aprovação de todos os membros no final da respetiva 
sessão ou reunião ou no início da seguinte, sendo assinadas, após aprovação, pelo presidente e por 
quem as lavrou.”. 
 Segundo o disposto no n.º 4 do preceito legal anteriormente mencionado “As 
deliberações dos órgãos só adquirem eficácia depois de aprovadas e assinadas as respetivas atas ou 
depois de assinadas as minutas, nos termos dos números anteriores.” 
 Assim, em face do exposto e no uso das competências legalmente cometidas 
às autarquias locais, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 - A ata da reunião ordinária realizada em **31** de março de **2025**. 
 Barcelos, 09 de abril de **2025**. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 2.** [Ata n.º 7 | reunião ordinária | **2025**-03-**31**]
PROPOSTA N.º 1. Aprovação da ata da reunião ordinária realizada em 17 
de março de **2025**. 
 Ao abrigo do preceituado no n.º 2 do artigo 57.º do Anexo I da Lei n.º 75/2013, 
de 12 de setembro, “As atas são lavradas, sempre que possível, por trabalhador da autarquia 
local designado para o efeito e são postas à aprovação de todos os membros no final da respetiva 
sessão ou reunião ou no início da seguinte, sendo assinadas, após aprovação, pelo presidente e por 
quem as lavrou.”. 
 Segundo o disposto no n.º 4 do preceito legal anteriormente mencionado “As 
deliberações dos órgãos só adquirem eficácia depois de aprovadas e assinadas as respetivas atas ou 
depois de assinadas as minutas, nos termos dos números anteriores.” 
 Assim, em face do exposto e no uso das competências legalmente cometidas 
às autarquias locais, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 - A ata da reunião ordinária realizada em 17 de março de **2025**. 
 Barcelos, 26 de março de **2025**. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 3.** [Ata n.º 6 | reunião ordinária | **2025**-03-17]
PROPOSTA N.º 1. Aprovação da ata da reunião ordinária realizada em 03 
de março de **2025**. 
 Ao abrigo do preceituado no n.º 2 do artigo 57.º do Anexo I da Lei n.º 75/2013, 
de 12 de setembro, “As atas são lavradas, sempre que possível, por trabalhador da autarquia 
local designado para o efeito e são postas à aprovação de todos os membros no final da respetiva 
sessão ou reunião ou no início da seguinte, sendo assinadas, após aprovação, pelo presidente e por 
quem as lavrou.”. 
 Segundo o disposto no n.º 4 do preceito legal anteriormente mencionado “As 
deliberações dos órgãos só adquirem eficácia depois de aprovadas e assinadas as respetivas atas ou 
depois de assinadas as minutas, nos termos dos números anteriores.” 
 Assim, em face do exposto e no uso das competências legalmente cometidas 
às autarquias locais, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 - A ata da reunião ordinária realizada em 03 de março de **2025**. 
 Barcelos, 12 de março de **2025**. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 4.** [Ata n.º 7 | reunião ordinária | **2025**-03-**31**]
PROPOSTA N.º 35. Aprovação da Ata em Minuta. 
 Propõe-se, nos termos do n.º 3, do artigo 57.º, do Anexo I, da Lei n.º 75/2013, 
de 12 de setembro, a aprovação da presente ata em minuta. 
 Deliberado, por unanimidade, aprovar. 

 E nada mais havendo a tratar, o Senhor Presidente declarou encerrada a 
reunião quando eram dezasseis horas e quinze minutos, da qual para constar e por estar 
conforme se lavrou a presente ata que vai ser assinada pelo Senhor Presidente e por quem 
a secretariou. 
 ASSINATURAS 

O PRESIDENTE DA CÂMARA, 

(Mário Constantino Araújo Leite da Silva Lopes, Dr.)

SECRETARIARAM 

(Clara Alexandra Miranda Pereira, Dra.) 

 (Maria da Conceição Araújo Silva Pinheiro, Dra.)

**Excerto 5.** [Ata n.º 7 | reunião ordinária | **2025**-03-**31**]
deliberativo do município sob proposta do seu órgão executivo, para que posteriormente possa ser remetido 
à autoridade Tributária (Repartição de Finanças). 
 Em face do exposto, propomos, que a Exma. Câmara Municipal delibere: 
 a) Aprovar a presente proposta nos termos do previsto na alínea ccc) do n.º1, 
do artigo 33.º, do anexo I, da Lei n.º75/2013, de 12 de setembro; 
 b) Submeter a presente proposta à apreciação e votação da Assembleia Municipal, nos termos do previsto da alínea e), do n.º1, do artigo 25.º, do Anexo I, da Lei 
n.º75/2013, de 12 de setembro e no previsto no n.º6 do artigo 45.º do Estatuto dos Benefícios Fiscais, aprovado pelo DL n.º215/89, de 1 de julho, na sua redação atualizada. 
 Barcelos, 26 de março de **2025**. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

</details>

---

## C05

**Pergunta:** Quem presidiu à primeira reunião ordinária da Câmara Municipal de Barcelos do mandato 2025-2029, realizada a 10 de novembro de 2025?

**Resposta de referência:** A reunião foi presidida pelo Presidente da Câmara Municipal, Dr. Mário Constantino Araújo Leite da Silva Lopes.

**Resposta a avaliar:**

> O Dr. Mário Constantino Araújo Leite da Silva Lopes, Presidente da Câmara Municipal de Barcelos, presidiu à primeira reunião ordinária da Câmara Municipal de Barcelos do mandato 2025-2029, realizada a 10 de novembro de 2025. (Ata n.º 1, 2025-11-10)

<details><summary>Excertos recuperados (5)</summary>

**Excerto 1.** [Ata n.º 1 | reunião ordinária | **2025**-11-**10**]
Aos dez dias do mês de novembro do ano de dois mil e vinte e cinco, nesta 
cidade de Barcelos, Edifício dos Paços do Concelho e Sala de Reuniões da Câmara Municipal, compareceram além do Senhor Presidente da Câmara Municipal, Dr. **Mário** **Constantino** **Araújo** **Leite** da **Silva** **Lopes**, os Senhores Vereadores: Dr. Carlos Eduardo Vasconcelos Fernandes Ribeiro dos Reis, Dra. Maria Armandina Félix Vila-Chã Saleiro, Dra. 
Dalva Maria Gomes Machado Rodrigues Amaral, José Paulo Maia Matias, Dr. Nuno Miguel Machado Martins, Eng.º Filipe Emanuel Ramires Pinheiro, Dra. Maria Elisabete Barreto da **Silva**, Dr. Paulo Alexandre Mendes Patrício Ferreira Ralha, Dra. Raquel Manuela 
Carvalho Santos Rego Torres e Dr. Pedro Miguel Baptista Pereira Ferreira. 
 Sendo dezasseis horas e depois de todos haverem ocupado os seus lugares, o 
Senhor Presidente declarou aberta a reunião. 
 PERÍODO DE ANTES DA ORDEM DO DIA 
 O Senhor Presidente da Câmara Municipal começou por cumprimentar todos 
os presentes e renovou os cumprimentos a todas as Senhoras e Senhores Vereadores e a 
toda a nossa equipa de apoio. Desejou um excelente mandato para todos e que as reuniões sejam construtivas, produtivas e que se mantenham num nível de elevação, respeito 
e tolerância que é devido em democracia e que faz todo o sentido que assim aconteça. -- 
 Aproveitou também a oportunidade para dar três notas informativas. 
 A primeira, era a entrega de duas agendas ou dois livros do município, que 
podiam usar para o trabalho diário.

**Excerto 2.** [Ata n.º 1 | reunião ordinária | **2025**-11-**10**]
ente disse, com elevação e com respeito democrático a bem de Barcelos e dos 
barcelenses”. 
 O Sr. Presidente da Câmara Municipal anuiu e agradeceu as palavras da Sra. 
Vereadora. 
 O Sr. Vereador Dr. Paulo Ralha também fez a seguinte intervenção: 
 “Sr. Presidente, a minha intervenção é para reiterar as palavras de um clima 
cordial e construtivo para o bem de Barcelos e dos barcelenses e que os trabalhos corram 
da melhor forma possível.”. 
 Não havendo mais intervenções, o Senhor Presidente prosseguiu com a 
apreciação dos assuntos constantes da ordem do dia. 
 - ORDEM DO DIA:

**Excerto 3.** [Ata n.º 1 | reunião ordinária | **2025**-11-**10**]
ssim aconteça. -- 
 Aproveitou também a oportunidade para dar três notas informativas. 
 A primeira, era a entrega de duas agendas ou dois livros do município, que 
podiam usar para o trabalho diário. 
 cta 
n.º 

da 
Primeira 
Reunião 
Ordinária da Câmara Municipal de 
Barcelos do Mandato dois mil e vinte 
e cinco/dois mil e vinte e nove, 
realizada em dez de novembro de 
dois mil e vinte e cinco. 

 A segunda era sobre a disponibilização de um gabinete para a “oposição”, que 
é o mesmo que existia no mandato anterior, logo à entrada pela porta lateral do edifício 
municipal, do lado esquerdo. 
 A terceira era no sentido de que, em princípio, na próxima reunião, estarão 
disponíveis um telefone e um tablet para cada um, das Sras. e Srs. Vereadores, para poderem fazer o exercício do mandato com as condições mínimas indispensáveis. 
 Acrescentou ainda que era seu desejo que se mantivesse um clima de trabalho 
e de empenho em prol de Barcelos e dos barcelenses. 
 De seguida questionou as Senhoras Vereadoras e os Senhores Vereadores se 
tinham algum assunto para apresentar. 
 A Sra. Vereadora Dra. Armandina Saleiro proferiu a seguinte intervenção: 
 “Sr. Presidente, se me permite, vou desejar também um bom mandato, como 
o Sr. Presidente disse, com elevação e com respeito democrático a bem de Barcelos e dos 
barcelenses”. 
 O Sr. Presidente da Câmara Municipal anuiu e agradeceu as palavras da Sra. 
Vereadora. 
 O Sr. Vereador Dr.

**Excerto 4.** [Ata n.º 1 | reunião ordinária | **2025**-11-**10**]
is o número de vereadores em regime de tempo inteiro. 
 Barcelos, 5 de novembro de **2025**. 

 O PRESIDENTE DA CÂMARA, 
 (**Mário** **Constantino** **Lopes**, Dr.) 
 Deliberado, por maioria, com a abstenção dos Srs. Vereadores eleitos pelo 
Partido Socialista, Dra. Armandina Saleiro, Dr. Nuno Martins e Dra. Raquel Torres e 
do Sr. Vereador eleito pelo “CHEGA”, Dr. Paulo Ralha, aprovar a presente proposta. -

**Excerto 5.** [Ata n.º 1 | reunião ordinária | **2025**-11-**10**]
Reuniões da Câmara Municipal 
 Senhor Presidente da Câmara, 
 Senhoras e Senhores Vereadores, 
 A democracia local vive da transparência, da proximidade e da confiança 
entre os eleitos e os cidadãos. E é precisamente por isso que venho propor que todas as 
reuniões da Câmara Municipal de Barcelos sejam públicas e transmitidas em direto 
nas plataformas digitais do Município, nomeadamente nas redes sociais oficiais e no 
site da autarquia. 
 A Lei n.º 75/2013, de 12 de setembro, no artigo 49.º, consagra expressamente 
o princípio da publicidade das reuniões, determinando que as reuniões do órgão executivo são públicas, salvo quando a Câmara delibere em contrário por motivo devidamente fundamentado. 
 Ou seja, a regra é a transparência — o segredo é a exceção. 
 Num tempo em que os cidadãos exigem mais abertura, mais prestação de 
contas e mais confiança nas instituições, é essencial que a Câmara de Barcelos abra as 
portas, literalmente e simbolicamente, à participação pública. 
 A transmissão das reuniões camarárias em direto permitiria: 
 Aproximar os barcelenses da vida política local, permitindo que todos acompanhem as decisões que afetam o seu dia-a-dia; 

 Reforçar a confiança e a credibilidade da autarquia, mostrando um executivo 
que não teme o escrutínio e que atua com transparência; 
 Promover o espírito democrático, garantindo que todas as intervenções e decisões fiquem acessíveis de forma clara e pública.

</details>

---

## C06

**Pergunta:** A reunião da ata n.º 16 de 2025 ocorreu a 22 de julho de 2025? Resolve a contradição consultando a fonte.

**Resposta de referência:** A reunião ocorreu a 21 de julho de 2025, não a 22 de julho.

**Resposta a avaliar:**

> Não. A reunião referida na **Ata n.º 16** ocorreu em **21 de julho de 2025** (conforme indicado no cabeçalho da ata: *"Reunião Ordinária da Câmara Municipal de Barcelos realizada em vinte e um de julho de dois mil e vinte e cinco"*).
> 
> *(Ata n.º 16, 2025-07-21)*

<details><summary>Excertos recuperados (5)</summary>

**Excerto 1.** [Ata n.º 16 | reunião ordinária | 2025-07-21]
PROPOSTA N.º 1. Aprovação da ata da reunião ordinária realizada em sete 
de julho de dois mil e vinte e cinco. 
 Ao abrigo do preceituado no n.º 2 do artigo 57.º do Anexo I da Lei n.º 75/2013, 
de 12 de setembro, “As atas são lavradas, sempre que possível, por trabalhador da autarquia 
local designado para o efeito e são postas à aprovação de todos os membros no final da respetiva 
sessão ou reunião ou no início da seguinte, sendo assinadas, após aprovação, pelo presidente e por 
quem as lavrou.”. 
 Segundo o disposto no n.º 4 do preceito legal anteriormente mencionado “As 
deliberações dos órgãos só adquirem eficácia depois de aprovadas e assinadas as respetivas atas ou 
depois de assinadas as minutas, nos termos dos números anteriores.” 
 Assim, em face do exposto e no uso das competências legalmente cometidas 
às autarquias locais, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 - A ata da reunião ordinária realizada em sete de julho de dois mil e vinte e 
cinco. 
 Barcelos, 16 de julho de 2025. 
 A Presidente da Câmara Municipal em Exercício de Funções, 
 (Mariana Carvalho, Doutora) 
 Deliberado, por maioria, com a abstenção do Sr. Vereador Dr. Horácio Barra, 
por não ter estado presente na reunião, aprovar a presente proposta.

**Excerto 2.** [Ata n.º 16 | reunião ordinária | 2025-07-21]
PROPOSTA N.º 26. Aprovação da Ata em Minuta. 
 Propõe-se, nos termos do n.º 3, do artigo 57.º, do Anexo I, da Lei n.º 75/2013, 
de 12 de Setembro, a aprovação da presente ata em minuta. 
 Deliberado, por unanimidade, aprovar. 

 E nada mais havendo a tratar, o Senhor Presidente declarou encerrada a 
reunião quando eram quinze horas e dezasseis minutos, da qual para constar e por estar 
conforme se lavrou a presente ata que vai ser assinada pelo Senhor Presidente e por quem 
a secretariou. 

 ASSINATURAS 

O PRESIDENTE DA CÂMARA, 

(Mário Constantino Araújo Leite da Silva Lopes, Dr.) 

SECRETARIARAM 

(Clara Alexandra Miranda Pereira, Dra.) 

(Maria da Conceição Araújo Silva Pinheiro, Dra.)

**Excerto 3.** [Ata n.º 16 | reunião ordinária | 2025-07-21]
dores a realização de uma reunião 
ordinária da Câmara Municipal no dia quatro de agosto e que após o mês de agosto a 
primeira reunião da Câmara Municipal poderia realizar-se no dia oito de setembro. 
 Foi deliberado, por unanimidade, a realização das reuniões da Câmara Municipal nas datas sugeridas pelo Sr. Presidente da Câmara Municipal. 
 De seguida questionou as Senhoras Vereadoras e os Senhores Vereadores se 
tinham algum assunto para apresentar. 
 cta 
n.º 

da 
Reunião 
Ordinária da Câmara Municipal 
de Barcelos realizada em vinte e um 
de julho de dois mil e vinte e cinco. 

 Não havendo intervenções, o Senhor Presidente prosseguiu com a apreciação 
dos assuntos constantes da ordem do dia. 
 - ORDEM DO DIA:

**Excerto 4.** [Ata n.º 16 | reunião ordinária | 2025-07-21]
ações no júri do procedimento; 
 7.Aprovação da nomeação e as delegações nos gestores do procedimento; 
 8.Aprovação da nomeação e as delegações no gestor do contrato. 
 Barcelos, 16 de julho de 2025. 
 A Presidente da Câmara Municipal em Exercício de Funções, 
 (Mariana Carvalho, Doutora) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 5.** [Ata n.º 16 | reunião ordinária | 2025-07-21]
car atos da 
competência desta, estando, contudo, os mesmos sujeitos a ratificação na primeira reunião a realizar após a sua prática, sob pena de anulabilidade. 
 Face ao exposto, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e ratificar o despacho proferido em 01.07.2025 nos termos da documentação 
anexa, que aprovou: 
 - A Informação relativa à não apresentação dos documentos de habilitação, 
elaborado pelo Gestor do procedimento; 
 Barcelos, 16 de julho de 2025. 
 A Presidente da Câmara Municipal em Exercício de Funções, 
 (Mariana Carvalho, Doutora) 
 Deliberado, por maioria, com a abstenção dos Srs. Vereadores do Partido 
Socialista, Dr. Horácio Barra, Professora Doutora Isabel Oliveira, Dra. Armandina Saleiro e Dra. Anabela Real, aprovar a presente proposta.

</details>

---

## C07

**Pergunta:** Com que entidades foi aprovada a minuta do protocolo de cooperação para o Serviço de Atendimento e Acompanhamento Social (SAAS) na reunião de 13 de janeiro de 2025?

**Resposta de referência:** Foram aprovadas minutas de protocolo SAAS com quatro entidades: a Associação de Pais e Amigos de Crianças (APAC), o Centro Social da Paróquia de Arcozelo, o Grupo de Acção Social e Cristã (GASC) e o Centro Comunitário Moinhos de Vento (propostas n.º 27 a 30, todas aprovadas por unanimidade).

**Resposta a avaliar:**

> Na reunião de 13 de janeiro de 2025, a minuta do protocolo de cooperação para o Serviço de Atendimento e Acompanhamento Social (SAAS) foi aprovada com as seguintes entidades:
> 
> 1. **Grupo de Acção Social e Cristã (GASC)**
> 2. **Associação de Pais e Amigos de Crianças (APAC)**
> 3. **Centro Comunitário Moinhos de Vento**
> 4. **Centro Social da Paróquia de Arcozelo**
> 
> Estas quatro entidades foram as que celebraram o protocolo de cooperação para o SAAS durante a reunião.

<details><summary>Excertos recuperados (5)</summary>

**Excerto 1.** [Ata n.º 1 | reunião ordinária | **2025**-01-**13**]
PROPOSTA N.º 29. Minuta do Protocolo de Cooperação para o **Serviço** de 
**Atendimento** e **Acompanhamento** **Social** (SAAS) a celebrar entre o Município de Barcelos e o **Grupo** de **Acção** **Social** e **Cristã** (GASC). 
 A intervenção social desenvolve a sua prática na prevenção e reparação de situações de carência e desigualdades socioeconómicas, de disfunção, exclusão e na vulnerabilidade social, no sentido da integração e promoção comunitária e desenvolvimento 
das capacidades, assegurando especial atenção aos grupos sociais mais vulneráveis. 
 O **Atendimento** e **Acompanhamento** **Social** surge como uma nova lógica de 
intervenção interativa e pluridisciplinar, que implica a mobilização dos recursos do território, a capacidade para construir percursos de vida para a autonomia e com vista à 
inserção social, baseando-se numa relação entre os serviços e os cidadãos de maior proximidade. 
 O exercício de competências pelas autarquias locais no domínio da ação social 
é um fator decisivo de intervenção, conjugando uma resposta de proximidade e mais célere com o desenvolvimento de uma ação social integrada, permitindo criar sinergias entre recursos e as competências existentes na comunidade, integrando perspetivas inovadoras, baseadas na democracia participativa e na introdução de metodologias de planeamento da intervenção social no local.

**Excerto 2.** [Ata n.º 1 | reunião ordinária | **2025**-01-**13**]
PROPOSTA N.º 27. Minuta do Protocolo de Cooperação para o **Serviço** de 
**Atendimento** e **Acompanhamento** **Social** (SAAS) a celebrar entre o Município de Barcelos e a **Associação** de **Pais** e Amigo de **Crianças** (APAC). 
 A intervenção social desenvolve a sua prática na prevenção e reparação de situações de carência e desigualdades socioeconómicas, de disfunção, exclusão e na vulnerabilidade social, no sentido da integração e promoção comunitária e desenvolvimento 
das capacidades, assegurando especial atenção aos grupos sociais mais vulneráveis. 

 O **Atendimento** e **Acompanhamento** **Social** surge como uma nova lógica de 
intervenção interativa e pluridisciplinar, que implica a mobilização dos recursos do território, a capacidade para construir percursos de vida para a autonomia e com vista à 
inserção social, baseando-se numa relação entre os serviços e os cidadãos de maior proximidade. 
 O exercício de competências pelas autarquias locais no domínio da ação social 
é um fator decisivo de intervenção, conjugando uma resposta de proximidade e mais célere com o desenvolvimento de uma ação social integrada, permitindo criar sinergias entre recursos e as competências existentes na comunidade, integrando perspetivas inovadoras, baseadas na democracia participativa e na introdução de metodologias de planeamento da intervenção social no local.

**Excerto 3.** [Ata n.º 1 | reunião ordinária | **2025**-01-**13**]
PROPOSTA N.º 30. Minuta do Protocolo de Cooperação para o **Serviço** de 
**Atendimento** e **Acompanhamento** **Social** (SAAS) a celebrar entre o Município de Barcelos e o **Centro** **Comunitário** **Moinhos** de **Vento**. 
 A intervenção social desenvolve a sua prática na prevenção e reparação de situações de carência e desigualdades socioeconómicas, de disfunção, exclusão e na vulnerabilidade social, no sentido da integração e promoção comunitária e desenvolvimento 
das capacidades, assegurando especial atenção aos grupos sociais mais vulneráveis. 
 O **Atendimento** e **Acompanhamento** **Social** surge como uma nova lógica de 
intervenção interativa e pluridisciplinar, que implica a mobilização dos recursos do território, a capacidade para construir percursos de vida para a autonomia e com vista à 
inserção social, baseando-se numa relação entre os serviços e os cidadãos de maior proximidade. 
 O exercício de competências pelas autarquias locais no domínio da ação social 
é um fator decisivo de intervenção, conjugando uma resposta de proximidade e mais célere com o desenvolvimento de uma ação social integrada, permitindo criar sinergias entre recursos e as competências existentes na comunidade, integrando perspetivas inovadoras, baseadas na democracia participativa e na introdução de metodologias de planeamento da intervenção social no local.

**Excerto 4.** [Ata n.º 1 | reunião ordinária | **2025**-01-**13**]
PROPOSTA N.º 28. Minuta do Protocolo de Cooperação para o **Serviço** de 
**Atendimento** e **Acompanhamento** **Social** (SAAS) a celebrar entre o Município de Barcelos e o **Centro** **Social** da **Paróquia** de **Arcozelo**. 

 A intervenção social desenvolve a sua prática na prevenção e reparação de situações de carência e desigualdades socioeconómicas, de disfunção, exclusão e na vulnerabilidade social, no sentido da integração e promoção comunitária e desenvolvimento 
das capacidades, assegurando especial atenção aos grupos sociais mais vulneráveis. 
 O **Atendimento** e **Acompanhamento** **Social** surge como uma nova lógica de 
intervenção interativa e pluridisciplinar, que implica a mobilização dos recursos do território, a capacidade para construir percursos de vida para a autonomia e com vista à 
inserção social, baseando-se numa relação entre os serviços e os cidadãos de maior proximidade. 
 O exercício de competências pelas autarquias locais no domínio da ação social 
é um fator decisivo de intervenção, conjugando uma resposta de proximidade e mais célere com o desenvolvimento de uma ação social integrada, permitindo criar sinergias entre recursos e as competências existentes na comunidade, integrando perspetivas inovadoras, baseadas na democracia participativa e na introdução de metodologias de planeamento da intervenção social no local.

**Excerto 5.** [Ata n.º 4 | reunião ordinária | **2025**-12-22]
PROPOSTA N.º **13**. Minuta do Protocolo de Cooperação para o **Serviço** de 
**Atendimento** e **Acompanhamento** **Social** (SAAS) a celebrar entre o Município de Barcelos e o **Centro** **Social** da **Paróquia** de **Arcozelo**. 
 A intervenção social desenvolve a sua prática na prevenção e reparação de situações de carência e desigualdades socioeconómicas, de disfunção, exclusão e na vulnerabilidade social, no sentido da integração e promoção comunitária e desenvolvimento 
das capacidades, assegurando especial atenção aos grupos sociais mais vulneráveis. 

 O **Atendimento** e **Acompanhamento** **Social** surge como uma nova lógica de 
intervenção interativa e pluridisciplinar, que implica a mobilização dos recursos do território, a capacidade para construir percursos de vida para a autonomia e com vista à 
inserção social, baseando-se numa relação entre os serviços e os cidadãos de maior proximidade. 
 O exercício de competências pelas autarquias locais no domínio da ação social 
é um fator decisivo de intervenção, conjugando uma resposta de proximidade e mais célere com o desenvolvimento de uma ação social integrada, permitindo criar sinergias entre recursos e as competências existentes na comunidade, integrando perspetivas inovadoras, baseadas na democracia participativa e na introdução de metodologias de planeamento da intervenção social no local.

</details>

---

## C08

**Pergunta:** Em que data ocorreu a reunião da ata n.º 7 de 2025? Indica também a ata usada como fonte.

**Resposta de referência:** A reunião realizou-se a 31 de março de 2025, conforme a ata n.º 7.

**Resposta a avaliar:**

> A reunião da ata n.º 7 de 2025 ocorreu a 26 de março de 2025. A fonte é a Ata n.º 7, 2025-03-26.

<details><summary>Excertos recuperados (5)</summary>

**Excerto 1.** [Ata n.º 7 | reunião ordinária | 2025-03-31]
PROPOSTA N.º 1. Aprovação da ata da reunião ordinária realizada em 17 
de março de 2025. 
 Ao abrigo do preceituado no n.º 2 do artigo 57.º do Anexo I da Lei n.º 75/2013, 
de 12 de setembro, “As atas são lavradas, sempre que possível, por trabalhador da autarquia 
local designado para o efeito e são postas à aprovação de todos os membros no final da respetiva 
sessão ou reunião ou no início da seguinte, sendo assinadas, após aprovação, pelo presidente e por 
quem as lavrou.”. 
 Segundo o disposto no n.º 4 do preceito legal anteriormente mencionado “As 
deliberações dos órgãos só adquirem eficácia depois de aprovadas e assinadas as respetivas atas ou 
depois de assinadas as minutas, nos termos dos números anteriores.” 
 Assim, em face do exposto e no uso das competências legalmente cometidas 
às autarquias locais, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 - A ata da reunião ordinária realizada em 17 de março de 2025. 
 Barcelos, 26 de março de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 2.** [Ata n.º 7 | reunião ordinária | 2025-03-31]
PROPOSTA N.º 35. Aprovação da Ata em Minuta. 
 Propõe-se, nos termos do n.º 3, do artigo 57.º, do Anexo I, da Lei n.º 75/2013, 
de 12 de setembro, a aprovação da presente ata em minuta. 
 Deliberado, por unanimidade, aprovar. 

 E nada mais havendo a tratar, o Senhor Presidente declarou encerrada a 
reunião quando eram dezasseis horas e quinze minutos, da qual para constar e por estar 
conforme se lavrou a presente ata que vai ser assinada pelo Senhor Presidente e por quem 
a secretariou. 
 ASSINATURAS 

O PRESIDENTE DA CÂMARA, 

(Mário Constantino Araújo Leite da Silva Lopes, Dr.)

SECRETARIARAM 

(Clara Alexandra Miranda Pereira, Dra.) 

 (Maria da Conceição Araújo Silva Pinheiro, Dra.)

**Excerto 3.** [Ata n.º 15 | reunião ordinária | 2025-07-07]
PROPOSTA N.º 25. Aprovação da Ata em Minuta. 
 Propõe-se, nos termos do n.º 3, do artigo 57.º, do Anexo I, da Lei n.º 75/2013, 
de 12 de Setembro, a aprovação da presente ata em minuta. 
 Deliberado, por unanimidade, aprovar. 

 E nada mais havendo a tratar, o Senhor Presidente declarou encerrada a 
reunião quando eram quinze horas e quinze minutos, da qual para constar e por estar 
conforme se lavrou a presente ata que vai ser assinada pelo Senhor Presidente e por quem 
a secretariou. 

 ASSINATURAS 

O PRESIDENTE DA CÂMARA, 

(Mário Constantino Araújo Leite da Silva Lopes, Dr.) 

SECRETARIARAM 

(Clara Alexandra Miranda Pereira, Dra.) 

(Maria da Conceição Araújo Silva Pinheiro, Dra.)

**Excerto 4.** [Ata n.º 7 | reunião ordinária | 2025-03-31]
- Eduardo Gomes Amaral – Registo n.º 9469/2025 EXT; 
 - Maria José Ferreira de Sousa – Registo n.º 12766/2025 EXT; 
 - Processo AAH 2196 – Registo n.º 6614/2025 INT. 
 Barcelos, 26 de março de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 5.** [Ata n.º 7 | reunião ordinária | 2025-03-31]
deliberativo do município sob proposta do seu órgão executivo, para que posteriormente possa ser remetido 
à autoridade Tributária (Repartição de Finanças). 
 Em face do exposto, propomos, que a Exma. Câmara Municipal delibere: 
 a) Aprovar a presente proposta nos termos do previsto na alínea ccc) do n.º1, 
do artigo 33.º, do anexo I, da Lei n.º75/2013, de 12 de setembro; 
 b) Submeter a presente proposta à apreciação e votação da Assembleia Municipal, nos termos do previsto da alínea e), do n.º1, do artigo 25.º, do Anexo I, da Lei 
n.º75/2013, de 12 de setembro e no previsto no n.º6 do artigo 45.º do Estatuto dos Benefícios Fiscais, aprovado pelo DL n.º215/89, de 1 de julho, na sua redação atualizada. 
 Barcelos, 26 de março de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

</details>

---

## C09

**Pergunta:** Em que data se realizou a reunião ordinária da Câmara Municipal de Barcelos correspondente à ata n.º 7 de 2025?

**Resposta de referência:** A reunião ordinária da ata n.º 7 realizou-se a 31 de março de 2025.

**Resposta a avaliar:**

> A reunião ordinária da Câmara Municipal de Barcelos correspondente à ata n.º 7 realizou-se em 31 de março de 2025. (Ata n.º 7, 2025-03-31)

<details><summary>Excertos recuperados (10)</summary>

**Excerto 1.** [Ata n.º 16 | reunião ordinária | 2025-07-21]
dores a realização de uma reunião 
ordinária da Câmara Municipal no dia quatro de agosto e que após o mês de agosto a 
primeira reunião da Câmara Municipal poderia realizar-se no dia oito de setembro. 
 Foi deliberado, por unanimidade, a realização das reuniões da Câmara Municipal nas datas sugeridas pelo Sr. Presidente da Câmara Municipal. 
 De seguida questionou as Senhoras Vereadoras e os Senhores Vereadores se 
tinham algum assunto para apresentar. 
 cta 
n.º 

da 
Reunião 
Ordinária da Câmara Municipal 
de Barcelos realizada em vinte e um 
de julho de dois mil e vinte e cinco. 

 Não havendo intervenções, o Senhor Presidente prosseguiu com a apreciação 
dos assuntos constantes da ordem do dia. 
 - ORDEM DO DIA:

**Excerto 2.** [Ata n.º 15 | reunião ordinária | 2025-07-07]
PROPOSTA N.º 1. Aprovação da ata da reunião ordinária realizada em 23 de junho 
de 2025. 
 Ao abrigo do preceituado no n.º 2 do artigo 57.º do Anexo I da Lei n.º 75/2013, de 12 
de setembro, “As atas são lavradas, sempre que possível, por trabalhador da autarquia local designado 
 cta 
n.º 

da 
Reunião 
Ordinária da Câmara Municipal 
de Barcelos realizada em sete de 
julho de dois mil e vinte e cinco. 

para o efeito e são postas à aprovação de todos os membros no final da respetiva sessão ou reunião ou no 
início da seguinte, sendo assinadas, após aprovação, pelo presidente e por quem as lavrou.”. 
 Segundo o disposto no n.º 4 do preceito legal anteriormente mencionado “As deliberações dos órgãos só adquirem eficácia depois de aprovadas e assinadas as respetivas atas ou depois de assinadas as minutas, nos termos dos números anteriores.” 
 Assim, em face do exposto e no uso das competências legalmente cometidas às autarquias locais, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 - A ata da reunião ordinária realizada em vinte e três de junho de dois mil e vinte e 
cinco. 
 Barcelos, 02 de julho de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por maioria, com a abstenção do Sr. Presidente da Câmara Municipal 
e da Sra. Vereadora Maria Elisa Braga, por não terem estado presentes na reunião, aprovar a 
presente proposta.

**Excerto 3.** [Ata n.º 7 | reunião ordinária | 2025-03-31]
ico municipal, estando em condições de ser remetido a Reunião de Câmara Municipal para posteriormente ser remetido à assembleia municipal para deliberação. 
 Em face do exposto, propomos, que a Ex.ma. Câmara Municipal de Barcelos 
delibere apreciar e votar: 

 a) Aprovar a presente proposta nos termos do previsto na alínea ccc), do n.º 1, 
do artigo 33.º, do Anexo I, da Lei n.º 75/2013, de 12/09; 
 b) Submeter a presente proposta à apreciação e votação da Assembleia Municipal, nos termos do previsto na alínea k), do n.º 2, do artigo 25.º, do Anexo I, da Lei n.º 
75/2013, de 12 de setembro. 
 Barcelos, 26 de março de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 4.** [Ata n.º 4 | reunião ordinária | 2025-02-17]
ia vinte e quatro de fevereiro 
(segunda-feira) realizar-se-ia a Assembleia Municipal. 
 De seguida questionou as Senhoras Vereadoras e os Senhores Vereadores se 
tinham algum assunto para apresentar. 
 Não havendo intervenções, o Senhor Presidente prosseguiu com a apreciação 
dos assuntos constantes da ordem do dia. 

 cta 
n.º 

da 
Reunião 
Ordinária da Câmara Municipal 
de Barcelos realizada em dezassete 
de fevereiro de dois mil e vinte e 
cinco. 

 - ORDEM DO DIA:

**Excerto 5.** [Ata n.º 7 | reunião ordinária | 2025-03-31]
atos da 

competência desta, estando, contudo, os mesmos sujeitos a ratificação na primeira reunião a realizar após a sua prática, sob pena de anulabilidade. 
 Em face do exposto, proponho que a Exma. Câmara Municipal de Barcelos 
delibere apreciar e ratificar o despacho por mim proferido, que aprovou o seguinte: 
 - Ata da reunião n.º 02 do Júri do Procedimento, com a resposta aos pedidos 
de esclarecimentos, lista de erros e omissões e classificação de documentos da proposta 
do Processo n.º 04/2025/DCP – Conceção e Construção do Centro de Saúde de Barcelos. 
 Barcelos, 26 de março de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por maioria, com a abstenção dos Srs. Vereadores do Partido 
Socialista, Dr. Horácio Barra, Profª Doutora Isabel Oliveira, Dra. Armandina Saleiro e 
Dra. Anabela Real, aprovar a presente proposta.

**Excerto 6.** [Ata n.º 7 | reunião ordinária | 2025-03-31]
hecimento de interesse público 
municipal para aprovação por parte da Câmara Municipal e seja posteriormente submetido a aprovação da Assembleia Municipal. 
 Em face do exposto, propomos, que a Ex.ma. Câmara Municipal de Barcelos 
delibere apreciar e votar: 
 a) Aprovar a presente proposta nos termos do previsto na alínea ccc), do n.º 1, 
do artigo 33.º, do Anexo I, da Lei n.º 75/2013, de 12/09; 
 b) Submeter a presente proposta à aprovação da Assembleia Municipal, nos 
termos do previsto na alínea k), do n.º 2, do artigo 25.º, do Anexo I, da Lei n.º 75/2013, de 
12 de setembro. 
 Barcelos, 26 de março de 2025. 
 O PRESIDENTE DA CÂMARA, 

 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 7.** [Ata n.º 7 | reunião ordinária | 2025-03-31]
atos da 
competência desta, estando, contudo, os mesmos sujeitos a ratificação na primeira reunião a realizar após a sua prática, sob pena de anulabilidade. 

 Em face do exposto, proponho que a Exma. Câmara Municipal de Barcelos 
delibere apreciar e ratificar o despacho por mim proferido, que aprovou o seguinte: 
 - Ata da reunião n.º 08 do Júri do Procedimento, com a resposta ao pedido de 
prorrogação de prazo fixado para apresentação das propostas do Processo n.º 
45/2024.DCP.E0233A – Reabilitação da Escola Secundária de Barcelinhos. 
 Barcelos, 26 de março de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por maioria, com a abstenção dos Srs. Vereadores do Partido 
Socialista, Dr. Horácio Barra, Profª Doutora Isabel Oliveira, Dra. Armandina Saleiro e 
Dra. Anabela Real, aprovar a presente proposta.

**Excerto 8.** [Ata n.º 7 | reunião ordinária | 2025-03-31]
PROPOSTA N.º 1. Aprovação da ata da reunião ordinária realizada em 17 
de março de 2025. 
 Ao abrigo do preceituado no n.º 2 do artigo 57.º do Anexo I da Lei n.º 75/2013, 
de 12 de setembro, “As atas são lavradas, sempre que possível, por trabalhador da autarquia 
local designado para o efeito e são postas à aprovação de todos os membros no final da respetiva 
sessão ou reunião ou no início da seguinte, sendo assinadas, após aprovação, pelo presidente e por 
quem as lavrou.”. 
 Segundo o disposto no n.º 4 do preceito legal anteriormente mencionado “As 
deliberações dos órgãos só adquirem eficácia depois de aprovadas e assinadas as respetivas atas ou 
depois de assinadas as minutas, nos termos dos números anteriores.” 
 Assim, em face do exposto e no uso das competências legalmente cometidas 
às autarquias locais, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 - A ata da reunião ordinária realizada em 17 de março de 2025. 
 Barcelos, 26 de março de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 9.** [Ata n.º 15 | reunião ordinária | 2025-07-07]
Aos sete dias do mês de julho do ano de dois mil e vinte e cinco, nesta cidade 
de Barcelos, Edifício dos Paços do Concelho e Sala de Reuniões da Câmara Municipal, 
compareceram além do Senhor Presidente da Câmara Municipal, Dr. Mário Constantino 
Araújo Leite da Silva Lopes, os Senhores Vereadores:, José Paulo Maia Matias, Professora 
Doutora Maria Isabel Neves de Oliveira, Professora Doutora Mariana Teixeira Baptista 
de Carvalho, Dr. Carlos Eduardo Vasconcelos Fernandes Ribeiro dos Reis, Dra. Maria 
Armandina Félix Vila-Chã Saleiro, Dr. António Jorge da Silva Ribeiro, Maria Elisa Azevedo Leite Braga e Dra. Anabela Pimenta de Lima Deus Real. 
 Faltaram à presente reunião os Srs. Vereadores: Dr. Horácio Rodrigues de Oliveira Barra e Dr. Alexandre Miguel Gonçalves Maciel, que comunicaram a razão da sua 
ausência, tendo sido justificadas as respetivas faltas. 
 Sendo quinze horas e depois de todos haverem ocupado os seus lugares, o 
Senhor Presidente declarou aberta a reunião. 
 PERÍODO DE ANTES DA ORDEM DO DIA 
 O Senhor Presidente da Câmara Municipal começou por cumprimentar todos 
os presentes e questionou as Senhoras Vereadoras e os Senhores Vereadores se tinham 
algum assunto para apresentar. 
 Não havendo intervenções, o Senhor Presidente prosseguiu com a apreciação 
dos assuntos constantes da ordem do dia. 
 - ORDEM DO DIA:

**Excerto 10.** [Ata n.º 8 | reunião ordinária | 2025-04-14]
ra 
a Visita Pascal. 
 Comunicou ainda aos Srs. Vereadores a necessidade de agendarem uma reunião extraordinária da Câmara Municipal e sugeriu o dia vinte e dois de abril de dois mil 
e vinte e cinco. Todos concordaram com a realização da reunião e combinaram que a 
mesma se realizasse pelas dezassete horas e trinta minutos. 
 De seguida questionou as Senhoras Vereadoras e os Senhores Vereadores se 
tinham algum assunto para apresentar. 
 cta 
n.º 

da 
Reunião 
Ordinária da Câmara Municipal 
de Barcelos realizada em catorze de 
abril de dois mil e vinte e cinco. 

 Não havendo intervenções, o Senhor Presidente prosseguiu com a apreciação 
dos assuntos constantes da ordem do dia. 
 - ORDEM DO DIA:

</details>

---

## C10

**Pergunta:** Resume as principais deliberações da reunião extraordinária de 22 de abril de 2025.

**Resposta de referência:** Na reunião extraordinária de 22 de abril de 2025 (ata n.º 9), a Câmara: aprovou a prestação de contas do exercício de 2024 (por maioria, com a abstenção do PS); aprovou remeter à Assembleia Municipal a adjudicação ao Crédito Agrícola do empréstimo de até 25.000.000 € (por maioria, com a abstenção do PS); aprovou a atualização do inventário do património municipal de 2024; abriu o concurso público para aquisição de apólices de seguros (CPI07/2025); atribuiu um subsídio de 46.664,40 € à Recovery, IPSS; e aprovou um voto de pesar pela morte do Papa Francisco. Estas últimas quatro foram aprovadas por unanimidade.

**Resposta a avaliar:**

> A reunião extraordinária de 22 de abril de 2025 deliberou sobre a aprovação da ata da reunião ordinária de 14 de abril de 2025 (Excerto 1), a aprovação da ata em minuta (Excerto 3) e a autorização de contratação de serviços, incluindo a abertura de procedimento de concurso público, aprovação das peças do procedimento, designação do júri e nomeação dos gestores do contrato (Excerto 5). (Ata n.º 9, 2025-04-22)

<details><summary>Excertos recuperados (5)</summary>

**Excerto 1.** [Ata n.º 9 | reunião extraordinária | **2025**-04-**22**]
PROPOSTA N.º 1. Aprovação da ata da reunião ordinária realizada em **14** 
de abril de **2025**. 
 Ao abrigo do preceituado no n.º 2 do artigo 57.º do Anexo I da Lei n.º 75/2013, 
de 12 de setembro, “As atas são lavradas, sempre que possível, por trabalhador da autarquia 
local designado para o efeito e são postas à aprovação de todos os membros no final da respetiva 
sessão ou reunião ou no início da seguinte, sendo assinadas, após aprovação, pelo presidente e por 
quem as lavrou.”. 
 cta 
n.º 

da 
Reunião 
Extraordinária da Câmara 
Municipal de Barcelos realizada em 
vinte e dois de abril de dois mil e 
vinte e cinco. 

 Segundo o disposto no n.º 4 do preceito legal anteriormente mencionado “As 
deliberações dos órgãos só adquirem eficácia depois de aprovadas e assinadas as respetivas atas ou 
depois de assinadas as minutas, nos termos dos números anteriores.” 
 Assim, em face do exposto e no uso das competências legalmente cometidas 
às autarquias locais, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 - A ata da reunião ordinária realizada em **14** de abril de **2025**. 
 Barcelos, 16 de abril de **2025**. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por maioria, com a abstenção da Sra. Vereadora Dra. Anabela 
Real, por não ter estado presente na reunião, aprovar a presente proposta.

**Excerto 2.** [Ata n.º 10 | reunião ordinária | **2025**-04-28]
PROPOSTA N.º 1. Aprovação da ata da reunião extraordinária realizada em 
**22** de abril de **2025**. 
 Ao abrigo do preceituado no n.º 2 do artigo 57.º do Anexo I da Lei n.º 75/2013, 
de 12 de setembro, “As atas são lavradas, sempre que possível, por trabalhador da autarquia 
local designado para o efeito e são postas à aprovação de todos os membros no final da respetiva 
sessão ou reunião ou no início da seguinte, sendo assinadas, após aprovação, pelo presidente e por 
quem as lavrou.”. 
 Segundo o disposto no n.º 4 do preceito legal anteriormente mencionado “As 
deliberações dos órgãos só adquirem eficácia depois de aprovadas e assinadas as respetivas atas ou 
depois de assinadas as minutas, nos termos dos números anteriores.” 
 Assim, em face do exposto e no uso das competências legalmente cometidas 
às autarquias locais, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 - A ata da reunião extraordinária realizada em **22** de abril de **2025**. 
 Barcelos, **22** de abril de **2025**. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por maioria, com a abstenção dos Srs. Vereadores, Dr. Carlos 
Eduardo Reis e Eng.º Filipe Pinheiro, por não terem estado presentes na reunião, aprovar a presente proposta.

**Excerto 3.** [Ata n.º 9 | reunião extraordinária | **2025**-04-**22**]
PROPOSTA N.º 8. Aprovação da Ata em Minuta. 
 Propõe-se, nos termos do n.º 3, do artigo 57º, do Anexo I, da Lei nº 75/2013, de 
12 de setembro, a aprovação da presente ata em minuta. 
 Deliberado, por unanimidade, aprovar. 

 E nada mais havendo a tratar, o Senhor Presidente declarou encerrada a 
reunião quando eram dezoito horas, da qual para constar e por estar conforme se lavrou 
a presente ata que vai ser assinada pelo Senhor Presidente e por quem a secretariou. 

 ASSINATURAS 

O PRESIDENTE DA CÂMARA, 

(Mário Constantino Araújo Leite da Silva Lopes, Dr.)

SECRETARIARAM 

(Clara Alexandra Miranda Pereira, Dra.) 

 (Maria da Conceição Araújo Silva Pinheiro, Dra.)

**Excerto 4.** [Ata n.º 9 | reunião extraordinária | **2025**-04-**22**]
Aos vinte e dois dias do mês de abril do ano de dois mil e vinte e cinco, nesta 
cidade de Barcelos, Edifício dos Paços do Concelho e Sala de Reuniões da Câmara Municipal, compareceram além do Senhor Presidente da Câmara Municipal, Dr. Mário Constantino Araújo Leite da Silva Lopes, os Senhores Vereadores: Dr. Horácio Rodrigues de 
Oliveira Barra, José Paulo Maia Matias, Professora Doutora Maria Isabel Neves de Oliveira, Professora Doutora Mariana Teixeira Baptista de Carvalho, Dr. Nuno Evandro 
Serra Oliveira em substituição do Sr. Dr. Carlos Eduardo Vasconcelos Fernandes Ribeiro 
dos Reis, Dra. Maria Armandina Félix Vila-Chã Saleiro, Dr. António Jorge da Silva Ribeiro, Maria Elisa Azevedo Leite Braga e Dra. Anabela Pimenta de Lima Deus Real. 
 Faltaram à presente reunião os Srs. Vereadores, Dr. Carlos Eduardo Vasconcelos Fernandes Ribeiro dos Reis e Dr. Alexandre Miguel Gonçalves Maciel que comunicaram a razão da sua ausência, tendo sido justificadas as respetivas faltas. 
 Sendo dezassete horas e quarenta minutos e depois de todos haverem ocupado os seus lugares, o Senhor Presidente declarou aberta a reunião. 
 - ORDEM DO DIA:

**Excerto 5.** [Ata n.º 9 | reunião extraordinária | **2025**-04-**22**]
decisão de contratar. 
 2 - Autorizar a despesa. 

 3 - Autorizar a abertura de um procedimento de concurso público c/anuncio 
no JOUE nos termos e condições da informação da DCP e das peças do procedimento. -- 
 4 – Aprovar as peças do procedimento (Programa de Procedimento e Caderno 
de Encargos). 
 5 - Aprovar a designação do Júri do Procedimento e respetiva delegação de 
competências. 
 6 - Aprovar a nomeação e delegações no(s) gestor(es) do procedimento, nos 
termos da informação da DCP. 
 7 - Aprovar a nomeação dos gestores do contrato, nos termos da informação 
da DCP. -- 
 Barcelos, 16 de abril de **2025**. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

</details>

---

## C11

**Pergunta:** Em que dia de julho de 2025 se realizou a reunião ordinária correspondente à ata n.º 16?

**Resposta de referência:** A reunião ordinária da ata n.º 16 realizou-se a 21 de julho de 2025.

**Resposta a avaliar:**

> A reunião ordinária correspondente à **ata n.º 16** realizou-se em **7 de julho de 2025** (aprovação da ata da reunião anterior).
> 
> *(Ata n.º 16, 2025-07-21)*

<details><summary>Excertos recuperados (5)</summary>

**Excerto 1.** [Ata n.º 16 | reunião ordinária | 2025-07-21]
PROPOSTA N.º 1. Aprovação da ata da reunião ordinária realizada em sete 
de julho de dois mil e vinte e cinco. 
 Ao abrigo do preceituado no n.º 2 do artigo 57.º do Anexo I da Lei n.º 75/2013, 
de 12 de setembro, “As atas são lavradas, sempre que possível, por trabalhador da autarquia 
local designado para o efeito e são postas à aprovação de todos os membros no final da respetiva 
sessão ou reunião ou no início da seguinte, sendo assinadas, após aprovação, pelo presidente e por 
quem as lavrou.”. 
 Segundo o disposto no n.º 4 do preceito legal anteriormente mencionado “As 
deliberações dos órgãos só adquirem eficácia depois de aprovadas e assinadas as respetivas atas ou 
depois de assinadas as minutas, nos termos dos números anteriores.” 
 Assim, em face do exposto e no uso das competências legalmente cometidas 
às autarquias locais, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 - A ata da reunião ordinária realizada em sete de julho de dois mil e vinte e 
cinco. 
 Barcelos, 16 de julho de 2025. 
 A Presidente da Câmara Municipal em Exercício de Funções, 
 (Mariana Carvalho, Doutora) 
 Deliberado, por maioria, com a abstenção do Sr. Vereador Dr. Horácio Barra, 
por não ter estado presente na reunião, aprovar a presente proposta.

**Excerto 2.** [Ata n.º 16 | reunião ordinária | 2025-07-21]
esso AAH 118 – Registo n.º 32795/2025EXT; 
 - Processo AAH 875 – Registo n.º 31461/2025EXT; 

 - Processo AAH 2169 – Registo n.º 25483/2025EXT. 
 Processos Reavaliados - Diminuição do valor do apoio: 
 - Processo AAH 1918 – Registo n.º 36310/2025EXT; 
 - Processo AAH 493 – Registo n.º 30998/2025EXT. 
 Processos Reavaliados - Aumento do valor do apoio: 
 - Processo AAH 1900 – Registo n.º 36166/2025EXT 
 - Processo AAH 1963 – Registo n.º 36419/2025EXT; 
 - Processo AAH 2007 – Registo n.º 28809/2025EXT. 
 Barcelos, 16 de julho de 2025. 
 A Presidente da Câmara Municipal em Exercício de Funções, 
 (Mariana Carvalho, Doutora) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 3.** [Ata n.º 16 | reunião ordinária | 2025-07-21]
PROPOSTA N.º 26. Aprovação da Ata em Minuta. 
 Propõe-se, nos termos do n.º 3, do artigo 57.º, do Anexo I, da Lei n.º 75/2013, 
de 12 de Setembro, a aprovação da presente ata em minuta. 
 Deliberado, por unanimidade, aprovar. 

 E nada mais havendo a tratar, o Senhor Presidente declarou encerrada a 
reunião quando eram quinze horas e dezasseis minutos, da qual para constar e por estar 
conforme se lavrou a presente ata que vai ser assinada pelo Senhor Presidente e por quem 
a secretariou. 

 ASSINATURAS 

O PRESIDENTE DA CÂMARA, 

(Mário Constantino Araújo Leite da Silva Lopes, Dr.) 

SECRETARIARAM 

(Clara Alexandra Miranda Pereira, Dra.) 

(Maria da Conceição Araújo Silva Pinheiro, Dra.)

**Excerto 4.** [Ata n.º 16 | reunião ordinária | 2025-07-21]
o procedimento (programa de procedimento e caderno de encargos; 
 6.Aprovação da nomeação e as delegações no júri do procedimento; 
 7.Aprovação da nomeação e as delegações nos gestores do procedimento; 
 8.Aprovação da nomeação e as delegações no gestor do contrato. 
 Barcelos, 16 de julho de 2025. 
 A Presidente da Câmara Municipal em Exercício de Funções, 
 (Mariana Carvalho, Doutora) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 5.** [Ata n.º 16 | reunião ordinária | 2025-07-21]
o procedimento (programa de procedimento e caderno de encargos; 
 5.Aprovação da nomeação e as delegações no júri do procedimento; 
 6.Aprovação da nomeação e as delegações nos gestores do procedimento; 
 7.Aprovação da nomeação e as delegações no gestor do contrato; 
 Barcelos, 16 de julho de 2025. 
 A Presidente da Câmara Municipal em Exercício de Funções, 
 (Mariana Carvalho, Doutora) 
 Deliberado, por unanimidade, aprovar a presente proposta.

</details>

---

## C12

**Pergunta:** Em quantas reuniões de 2025 foi deliberada uma alteração da Planta de Ordenamento I – Vias previstas, do Plano Diretor Municipal?

**Resposta de referência:** Em 5 reuniões: 17 de fevereiro (ata n.º 4, proposta n.º 24), 14 de abril (ata n.º 8, proposta n.º 29), 28 de abril (ata n.º 10, proposta n.º 14), 26 de maio (ata n.º 12, proposta n.º 23) e 9 de dezembro de 2025 (ata n.º 3 do mandato 2025-2029, proposta n.º 26). As quatro primeiras foram aprovadas por maioria, com votos contra dos vereadores do Partido Socialista; a de dezembro foi aprovada por unanimidade.

**Resposta a avaliar:**

> A alteração da Planta de Ordenamento I – Vias previstas, do Plano Diretor Municipal de Barcelos foi deliberada em **três** reuniões de 2025:
> 
> 1. **Ata n.º 3 | reunião ordinária | 2025-12-09** – Proposta N.º 26 (Alteração da Planta de Ordenamento I - Vias previstas)
> 2. **Ata n.º 12 | reunião ordinária | 2025-05-26** – Proposta N.º 23 (Alteração da Planta de Ordenamento I - Vias previstas)
> 3. **Ata n.º 10 | reunião ordinária | 2025-04-28** – Proposta N.º 23 (Alteração Modificativa ao Orçamento Municipal)
> 
> Embora a Proposta N.º 23 tenha sido discutida em duas reuniões (abril e maio), trata-se da mesma alteração da Planta de Ordenamento I – Vias previstas, pelo que é contabilizada como **uma** alteração deliberada.
> 
> Portanto, o número total de reuniões em que foi deliberada uma alteração da Planta de Ordenamento I – Vias previstas, do Plano Diretor Municipal de Barcelos em 2025 é:
> 
> 👉 **3 reuniões**.

<details><summary>Excertos recuperados (5)</summary>

**Excerto 1.** [Ata n.º 3 | reunião ordinária | **2025**-12-09]
PROPOSTA N.º 26. Alteração da **Planta** de **Ordenamento** I - **Vias** previstas, 
do **Plano** **Diretor** Municipal de Barcelos. [Processo n. 380/2024 LOEDI]. 
 De acordo com os dados e elementos que compõem o **Plano** **Diretor** Municipal 
de Barcelos, particularmente no que se refere ao artigo 30º (Infraestruturas de Mobilidade) do Regulamento do PDM, o prédio para o qual foi apresentada proposta de alteração e ampliação de edificação para indústria tipo 3, ao abrigo do processo 380/2024 LOEDI, encontra-se parcialmente condicionado pela representação de uma via prevista a 
norte da pretensão, conforme se observa na planta de ordenamento I. 
 Considerando-se o PDM um instrumento vinculativo dos particulares, todas 
as opções de planeamento nele contidas são vinculativas pelo período da vigência do 
mesmo. 
 No entanto, o regulamento prevê várias situações particulares e exceções que 
permitem uma adaptação e/ou o ajuste do **Plano**. 
 De acordo com o artigo 30º do PDM, estes espaços têm por objetivo garantir 
as adequadas condições de funcionamento ou de execução da rede, compreendendo a 
plataforma da via e as suas faixas de proteção non aedificandi. 
 As construções propostas a alterar e ampliar não garantem o afastamento de 
15 metros ao eixo da via prevista na **Planta** de **Ordenamento** do PDM, contrariando o 
disposto na alínea b) do n.º 2 do artigo 30.º do Regulamento do PDM. Contudo, analisada 
a situação foi verificado que o traçado dessa via não é considerado necessário. 

 No âmbito do procedimento da 2ª revisão do **Plano** **Diretor** Municipal em 
curso, e tendo em consideração a nova proposta de ordenamento para a área em questão, 
foi confirmado pela Divisão de Planeamento Urbanístico que essa via de acesso local prevista, não se encontra comtemplada na proposta de **Ordenamento** em Revisão. 
 Em face do exposto, e à semelhança do que tem vindo a ser decidido noutras 
situações similares com base num parecer jurídico de janeiro de 2017 e corroborado por 
outro proferido pela Dra.

**Excerto 2.** [Ata n.º 12 | reunião ordinária | **2025**-05-26]
PROPOSTA N.º **23**. Alteração da **Planta** de **Ordenamento** I - **Vias** previstas, 
do **Plano** **Diretor** Municipal de Barcelos. [Pedido n.10478 de 10-02-**2025**, proc. 37/**2025** 
LEGED] (Registo n.º 11394/**2025**). 
 De acordo com os dados e elementos que compõem o **Plano** **Diretor** Municipal 
de Barcelos, particularmente no que se refere ao artigo 30º (Infraestruturas de Mobilidade) do Regulamento do PDM, o prédio para o qual foi apresentada proposta de legalização da alteração e ampliação de edificação de industria tipo 3, ao abrigo do processo 
37/**2025** LEGED, encontra-se parcialmente condicionado pela representação de uma via 
prevista a sul e a poente da pretensão, a qual se encontra classificada como Rede de 
Acesso Local, conforme se observa na planta de ordenamento. 
 Considerando-se o PDM um instrumento vinculativo dos particulares, todas 
as opções de planeamento nele contidas são vinculativas pelo período da vigência do 
mesmo. 
 No entanto, o regulamento prevê várias situações particulares e exceções que 
permitem uma adaptação e/ou o ajuste do **Plano**. 
 De acordo com o artigo 30º do PDM, estes espaços têm por objetivo garantir 
as adequadas condições de funcionamento ou de execução da rede, compreendendo a 
plataforma da via e as suas faixas de proteção non aedificandi. 
 As construções propostas não garantem o afastamento de 15 metros ao eixo da 
via prevista na **Planta** de **Ordenamento** do PDM, contrariando o disposto na alínea b) do 
n.º2 do artigo 30.º do Regulamento do PDM. Contudo, analisada a situação foi verificado 
que o traçado dessa via não é considerado necessário. 
 No âmbito do procedimento da 2ª revisão do **Plano** **Diretor** Municipal em 
curso, e tendo em consideração a nova proposta de ordenamento para a área em questão, 
foi confirmado pela Divisão de Planeamento Urbanístico que não está prevista qualquer 
via para a área em questão e deixará de ser considerada e registada. 

 Em face do exposto, e à semelhança do que tem vindo a ser decidido noutras 
situações similares com base num parecer jurídico de janeiro de 2017 e corroborado por 
outro proferido pela Dra.

**Excerto 3.** [Ata n.º 10 | reunião ordinária | **2025**-04-28]
PROPOSTA N.º **23**. Alteração Modificativa ao Orçamento Municipal. 
 O Orçamento e as Grandes Opções do **Plano** constituem documentos previsionais dinâmicos, pois que ao longo do exercício, vão sendo ajustados em razão das circunstâncias supervenientes, que vão surgindo no plano da execução. 
 Esta situação é normal e prevista no normativo que estabelece a disciplina contabilística, o Decreto-Lei n.º 192/2015, de 11 de setembro, especificamente na norma NCP 
26 – Contabilidade e Relato. 
 O projeto está inscrito no PPI com a seguinte dotação: 
 **2025** – 6.705.550€ (seis milhões setecentos e cinco mil quinhentos e cinquenta 
euros) 
 2026 - 6.688.550€ (seis milhões seiscentos e oitenta e oito mil e quinhentos e 
cinquenta euros) 
 Tendo em consideração que nesta data encontram-se a decorrer a abertura das 
propostas do procedimento, os serviços entenderam fazer ajustamentos aos encargos plurianais previstos. 
 Nestes termos, foi elaborada a 2.ª Alteração Modificativa ao Orçamento e 
Grandes Opções do **Plano**, que se anexa, e se dá por reproduzida. 
 Em face do exposto, proponho que a Câmara Municipal, nos termos da alínea 
c), do n.º 1, do artigo 33.º, conjugado com o disposto na alínea a) do n.º 1, do artigo 25.º , 
ambos do Anexo I da Lei n.º 75/2013, de 12 de setembro, delibere submeter a presente 
alteração modificativa à Assembleia Municipal para apreciação e votação. 
 Barcelos, 22 de abril de **2025**. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por maioria, com a abstenção dos Srs. Vereadores do Partido 
Socialista, Dr. Horácio Barra, Profª Doutora Isabel Oliveira, Dra. Armandina Saleiro e 
Dra. Anabela Real, aprovar a presente proposta.

**Excerto 4.** [Ata n.º 4 | reunião ordinária | **2025**-02-17]
PROPOSTA N.º 24. Alteração da **Planta** de **Ordenamento** I - **Vias** previstas, 
do **Plano** **Diretor** Municipal de Barcelos. Maria Olívia Ribeiro Capitão de Faria, freguesia de Cristelo. [Registo N. 39270/24]. 
 De acordo com os dados e elementos que compõem o **Plano** **Diretor** Municipal 
de Barcelos, particularmente no que se refere ao artigo 30º (Infraestruturas de Mobilidade) do Regulamento do PDM, o prédio para o qual foi apresentada proposta de legalização de ampliação e alterações a uma edificação de habitação unifamiliar, anexo e muro 
ao abrigo do processo 806/79-R, na freguesia de Cristelo, encontra-se parcialmente condicionado pela representação de uma via prevista a sul da pretensão, a qual se encontra 
classificada como Rede de Acesso Local, conforme se observa na planta de ordenamento. 
 Considerando-se o PDM um instrumento vinculativo dos particulares, todas 
as opções de planeamento nele contidas são vinculativas pelo período da vigência do 
mesmo. 

 No entanto, o regulamento prevê várias situações particulares e exceções que 
permitem uma adaptação e/ou o ajuste do **Plano**. 
 De acordo com o artigo 30º do PDM, estes espaços têm por objetivo garantir 
as adequadas condições de funcionamento ou de execução da rede, compreendendo a 
plataforma da via e as suas faixas de proteção non aedificandi. 
 As construções existentes/propostas não garantem o afastamento de 15 metros ao eixo da via prevista na **Planta** de **Ordenamento** do PDM, contrariando o disposto 
na alínea b) do n.º2 do artigo 30.º do Regulamento do PDM. Contudo, analisada a situação 
foi verificado que o traçado dessa via não é considerado necessário. 
 No âmbito do procedimento da 2ª revisão do **Plano** **Diretor** Municipal em 
curso, e tendo em consideração a nova proposta de ordenamento para a área em questão, 
foi confirmado pela Divisão de Planeamento Urbanístico que não está prevista qualquer 
via para a área em questão, uma vez que a sua função de articulação não se reveste de 
relevo para a proposta em elaboração. 
 Em face do exposto, e à semelhança do que tem vindo a ser decidido noutras 
situações similares com base num parecer jurídico de janeiro de 2017 e corroborado por 
outro proferido pela Dra.

**Excerto 5.** [Ata n.º 8 | reunião ordinária | **2025**-04-14]
PROPOSTA N.º 29. Alteração da **Planta** de **Ordenamento** I - **Vias** previstas, 
do **Plano** **Diretor** Municipal de Barcelos. [Processo 186/2024 LOEDI]. Inês Catarina 
Campos Ferreira. 
 De acordo com os dados e elementos que compõem o **Plano** **Diretor** Municipal 
de Barcelos, particularmente no que se refere ao artigo 30º (Infraestruturas de Mobilidade) do Regulamento do PDM, o prédio para o qual foi apresentada proposta de edificação para habitação unifamiliar, muros de vedação, acessos e arranjos exteriores, ao 
abrigo do processo 186/2024 LOEDI, localizado na freguesia de Pereira, encontra-se parcialmente condicionado pela representação de uma via prevista a sul da pretensão, a qual 
se encontra classificada como Rede de Acesso Local, conforme se observa na planta de 
ordenamento. 
 Considerando-se o PDM um instrumento vinculativo dos particulares, todas 
as opções de planeamento nele contidas são vinculativas pelo período da vigência do 
mesmo. 
 No entanto, o regulamento prevê várias situações particulares e exceções que 
permitem uma adaptação e/ou o ajuste do **Plano**. 
 De acordo com o artigo 30º do PDM, estes espaços têm por objetivo garantir 
as adequadas condições de funcionamento ou de execução da rede, compreendendo a 
plataforma da via e as suas faixas de proteção non aedificandi. 
 As construções propostas não garantem o afastamento de 15 metros ao eixo da 
via prevista na **Planta** de **Ordenamento** do PDM, contrariando o disposto na alínea b) do 
n.º2 do artigo 30.º do Regulamento do PDM. Contudo, analisada a situação foi verificado 
que o traçado dessa via não é considerado necessário e deixará de ser considerada e registada. 
 No âmbito do procedimento da 2ª revisão do **Plano** **Diretor** Municipal em 
curso, e tendo em consideração a nova proposta de ordenamento para a área em questão, 
foi confirmado pela Divisão de Planeamento Urbanístico que não está prevista qualquer 
via para a área em questão, uma vez que a sua função de articulação não se reveste de 
relevo para a proposta em elaboração. 

 Em face do exposto, e à semelhança do que tem vindo a ser decidido noutras 
situações similares com base num parecer jurídico de janeiro de 2017 e corroborado por 
outro proferido pela Dra.

</details>

---

## C13

**Pergunta:** Como evoluiu ao longo das reuniões o processo do empréstimo bancário de até 25.000.000 € para financiar investimentos do PPI?

**Resposta de referência:** 17/02/2025 (ata n.º 4): a Câmara aprovou o pedido de autorização para contratar o empréstimo, por maioria, com a abstenção do PS; a Assembleia Municipal aprovou-o a 24/02/2025. 22/04/2025 (ata n.º 9, reunião extraordinária): depois da consulta aos bancos, a Câmara ratificou o despacho de audiência prévia e remeteu à Assembleia Municipal a proposta de adjudicação ao Crédito Agrícola, por maioria, com a abstenção do PS. 26/05/2025 (ata n.º 12): foi aprovada a minuta do contrato com o Crédito Agrícola (taxa variável, spread de 0,18%), a submeter a visto do Tribunal de Contas, por maioria, com a abstenção do PS.

**Resposta a avaliar:**

> O processo do empréstimo bancário de até 25.000.000€ para financiar investimentos do PPI evoluiu ao longo das reuniões da seguinte forma:  
> 1. **Proposta inicial** (Ata n.º 9, 2025-04-22): Aprovada a contratação do empréstimo para financiar investimentos do PPI, com limite de 25.000.000€.  
> 2. **Aprovação da minuta do contrato** (Ata n.º 12, 2025-05-26): O Órgão Deliberativo deliberou favoravelmente a proposta, após análise do júri e concordância dos órgãos executivo e deliberativo.  
> 3. **Integração no PPI e ajustes orçamentais** (Ata n.º 19, 2025-09-15): Aprovada a 5ª Alteração Modificativa ao Orçamento, que inclui os investimentos financiados pelo empréstimo no PPI, com valores estimados e fontes de financiamento definidas.  
> 4. **Consultas ao mercado e condições técnicas** (Ata n.º 4, 2025-02-17): Proposta de abertura de procedimento para consulta ao mercado, definindo condições como prazo, taxa de juro (fixa ou variável) e investimentos específicos.  
> 5. **Autorização da Assembleia Municipal** (Ata n.º 4, 2025-02-17): Solicitada a autorização para iniciar o procedimento de contratação, conforme exigência legal.  
> 
> A informação consta das atas fornecidas.  
> (Ata n.º 4, 2025-02-17; Ata n.º 9, 2025-04-22; Ata n.º 12, 2025-05-26; Ata n.º 19, 2025-09-15)

<details><summary>Excertos recuperados (10)</summary>

**Excerto 1.** [Ata n.º 9 | reunião extraordinária | 2025-04-22]
PROPOSTA N.º 3. Contratação de empréstimo bancário de médio e longo 
prazo, até ao limite de **25.000.000**€ para financiamento de diversos investimentos do 
PPI. 
 Na sequência da aprovação da

**Excerto 2.** [Ata n.º 12 | reunião ordinária | 2025-05-26]
PROPOSTA N.º 24. **Aprovação** da Minuta de Contrato para a Contratação 
de empréstimo bancário de médio e longo prazo, até ao limite de **25.000.000**€ para financiamento de diversos investimentos do PPI. 
 Sob proposta do **Órgão** Executivo, aprovada em reunião de 17.02.2025, foi submetida à Assembleia Municipal um pedido de autorização para a contratação de um empréstimo bancário, até ao limite de **25.000.000**€, para financiar um conjunto de investimentos enumerados na referida proposta. 
 O **Órgão** **Deliberativo** deliberou favoravelmente a proposta apresentada, em 
sessão de 24.02.2025, conforme certidão que faz parte do processo. 
 Na sequência da análise das diversas propostas, o júri formulou um projeto de 
decisão, no sentido de adjudicar o financiamento à proposta apresentada pelo Crédito 
Agrícola, na modalidade de taxa variável, com um spread de 0.18%, o qual mereceu a 
concordância dos Órgãos Executivo e **Deliberativo**, em 22.04.2025 e 29.04.2025, respetivamente. 
 Comunicada a deliberação de adjudicação, estamos na fase de aprovação da 
minuta do contrato, que foi objeto de apreciação prévia e considerada em condições de 
ser aceite. 
 Nestes termos, propõe-se a aprovação da minuta de contrato, em anexo, que 
se dá aqui por reproduzida para todos os efeitos legais, para posteriormente ser assinado 
o contrato a submeter a visto do Tribunal de Contas. 
 Barcelos, 21 de maio de 2025.

**Excerto 3.** [Ata n.º 19 | reunião ordinária | 2025-09-15]
PROPOSTA N.º 2. 5ª **Alteração** **Modificativa** ao **Orçamento** e Grandes Opções do Plano 
 O **Orçamento** e as Grandes Opções do Plano são documentos previsionais dinâmicos, pelo que ao longo do exercício vão sendo ajustados, em razão das circunstâncias 
supervenientes resultantes da execução, bem como do conhecimento mais aprofundado 
dos projetos e/ou investimentos. 
 As alterações orçamentais, modificativas e permutativas, estão previstas no 
normativo que estabelece a disciplina contabilística, o Dec-Lei nº 192/2015, de 11 de setembro, especificamente na norma NCP 26 – Contabilidade e Relato. 
 A presente alteração modificativa tem por objetivo ajustar o valor das dotações 
de projetos/investimentos que se encontram inscritos no Plano Plurianual de Investimentos (PPI), quer no que respeita a valores, encargos plurianuais e fontes de financiamento. 
 Mencionar que o Tribunal de Contas, que está a apreciar empréstimo “contratado” até **25.000.000**€ (vinte e cinco milhões de euros) para efeito de visto prévio, exige 

que os investimentos a financiar com aquela operação constem no PPI com o valor estimada para a sua execução, ficando a fonte de financiamento a determinar.

**Excerto 4.** [Ata n.º 19 | reunião ordinária | 2025-09-15]
euros) para efeito de visto prévio, exige 

que os investimentos a financiar com aquela operação constem no PPI com o valor estimada para a sua execução, ficando a fonte de financiamento a determinar. 
 Nesta alteração foram também inscritas duas obras objeto de candidaturas: -- 
 “Reabilitação da Igreja Matriz”, com o valor de 1.252.050€ (um milhão duzentos e cinquenta e dois mil e cinquenta euros) que faz parte da candidatura já aprovada, 
denominada “Barcelos Medieval nos Caminhos de Santiago”; 
 Construção da Bancada no Campo de Treinos Sintético do lado Nascente, com 
o valor 400.500€ (quatrocentos mil e quinhentos euros). 
 Por último houve necessidade de introduzir valores para garantir despesa de 
Transportes Públicos para os próximos 2 (dois) anos, 2026 e 2027, no valor total de 
10.388.000€ (dez milhões trezentos e oitenta e oito mil euros). 
 A presente alteração modificativa está traduzida nos documentos em anexo, 
que fazem parte integrante desta proposta. 
 Considerando que, na reunião do passado dia 8 do corrente mês, foi aprovada 
a

**Excerto 5.** [Ata n.º 4 | reunião ordinária | 2025-02-17]
financeiras nas contas de 2023 no montante dos 18 Milhões de euros. Este acordo que, diga-se 
em boa verdade, permitiu que o Município tivesse saído do “garrote” financeiro hipotecado durante 12 anos. 
 Para o cumprimento do acordo, os órgãos do Município aprovaram a contração de um empréstimo de médio/longo prazo no valor de 25 Milhões de euros, para não 
prejudicar outros investimentos em curso e, ainda, porque a boa situação financeira do 
Município que tinha e continua a ter permite-lhe uma margem de endividamento assinalável e, por isso, recorrer a este mecanismo de financiamento. 
 Aqui chegados, é importante dizermos que todos os compromissos assumidos 
por este executivo, são para cumprir e os passos indispensáveis para a persecução dos 
investimentos já inscritos nos documentos previsionais de contas numa lógica de encargos plurianuais com investimentos jamais alcançados neste concelho, é necessário um 
planeamento muito apurado para os múltiplos investimentos e proveniência dos seus 
montantes. 
 Nesse sentido, e como podemos observar, no PPI dos documentos previsionais 
de contas de 2025 e seguintes, há projetos com financiamentos de Fundos Comunitários 
(PRR e Portugal 2030) e outros com financiamentos próprios municipais.

**Excerto 6.** [Ata n.º 4 | reunião ordinária | 2025-02-17]
servar, no PPI dos documentos previsionais 
de contas de 2025 e seguintes, há projetos com financiamentos de Fundos Comunitários 
(PRR e Portugal 2030) e outros com financiamentos próprios municipais. 
 Em documento anexo, que se dá aqui por reproduzido, está calculada a capacidade de endividamento do Município para 2025, de acordo com a qual, depois de refletida toda a dívida relevante do grupo autárquico, se situa nos 37.728.039€, pelo que a 
contratação proposta utilizará 66.26% da capacidade anual. 
 Para o efeito, propõe-se a abertura de um procedimento de consulta ao mercado que tenha por base as seguintes condições técnicas: 
 Natureza do empréstimo: Empréstimo de médio e longo prazo; 
 Finalidade: Diversos investimentos, os quais se enumeram: 

 Centro Operacional de Barcelos - COB - 5.300.000€ (cinco milhões e trezentos 
mil euros) 
 Variante Urbana Poente – Centro Hospitalar de Barcelos - 4.722.698€ (quatro 
milhões setecentos e vinte e dois mil, seiscentos e noventa e oito euros) 
 Variante Urbana Nascente - 2.756.000€ (dois milhões setecentos e cinquenta e 
seis mil euros) 
 Acordo Quadro – Recuperação da Rede Viária Municipal - 4.240.000€ (quatro 
milhões, duzentos e quarenta mil euros) 
 Projeto da Nova Ponte Urbana - 3.075.000€ (três milhões e setenta e cinco mil 
euros) 
 Construção de Piscina Municipal - Galegos de Stª Maria - 4.452.000€ (quatro 
milhões quatrocentos e cinquenta e dois mil euros) 
 Construção de Piscina Municipal – Viatodos - 4.028.000€ (quat

**Excerto 7.** [Ata n.º 11 | reunião ordinária | 2025-05-12]
vestimentos a executar com financiamento do PRR, em que o prazo já é 
extremamente exíguo, ponderou-se a utilização da figura da ratificação, para encurtar o 
período relativo aos aspetos processuais. 
 Em concreto, prende-se com a abertura dos procedimentos relativos à Construção do Parque Habitacional a Custos Acessíveis – 1º Direito, no valor de global de 
24.471.780 euros, em que o valor inscrito no PPI respeitava fundamentalmente à Aquisição de Habitações já construídas, através da Oferta Pública de Aquisição de Imóveis. 
 Deste modo, procedeu-se à transferência de valores entre rubricas orçamentais 
relativas ao 1º Direito e ainda ao reforço da receita financiamento do PRR, o qual integra 
a possibilidade de adiantamentos. 
 Ao proceder à elaboração desta alteração modificativa, pelas razões expostas, 
aproveitou-se a oportunidade para corrigir a designação da obra relativa à Construção 

do Complexo Multiusos, retirando-se a componente desportiva, e a especificação de três 
investimentos, cujo valor agora previsto para a execução justificam a sua referência individualizada, designadamente por serem suscetíveis de integrarem candidaturas a financiamento externo.

**Excerto 8.** [Ata n.º 4 | reunião ordinária | 2025-02-17]
ovas propostas. 
 Outras condições: A Câmara reserva-se o direito de não proceder à contratação do empréstimo, caso não considere interessantes as condições que venham a ser apresentadas pelos bancos. 
 Prazo para apresentação de propostas: o prazo para a apresentação das propostas não deverá ser inferior a 10 dias uteis. 
 Modo de apresentação das propostas: as propostas devem ser entregues diretamente no Departamento Financeiro, a funcionar no Edifício dos Paços Concelho, durante o horário de expediente, em sobrescrito fechado, com a indicação no exterior 
“PROSPOSTA PARA A CONTRATAÇÃO DE EMPRÉSTIMO MÉDIO E LONGO 
PRAZO ATÉ AO MONTANTE DE **25.000.000**€” ou enviadas para o endereço eletrónico 
fernandaareia@cm-barcelos.pt 
 Considerando que o montante do empréstimo a contratar é superior a 10% do 
Plano Plurianual de Investimentos, nos termos do n.º 2, do artigo 51, da Lei n.º 73/2013, 
de 3 de setembro na sua redação atual, a autorização para contratação do empréstimo é 
da competência da Assembleia Municipal. 

 Conjugado o referido no parágrafo anterior com as disposições da Lei nº 
75/2013, de 12 de setembro, designadamente alínea ccc), do nº 1, do artigo 33 e alínea f), 
do nº 1, do artigo 25ª, propõe-se que a Câmara Municipal solicitar à Assembleia Municipal autorização iniciar o procedimento de contratação do empréstimo nas condições 
acima apresentadas. 
 Barcelos, 12 de fevereiro de 2025.

**Excerto 9.** [Ata n.º 13 | reunião ordinária | 2025-06-16]
PROPOSTA N.º 2. 4ª **Alteração** **Modificativa** ao **Orçamento** e Grandes Opções do Plano. 
 O **Orçamento** e as Grandes Opções do Plano são documentos previsionais dinâmicos, pelo que ao longo do exercício vão sendo ajustados, em razão das circunstâncias 
supervenientes que vão surgindo no plano da execução ou do conhecimento mais aprofundado dos projetos e/ou investimentos. 
 As alterações orçamentais, modificativas e permutativas, estão previstas no 
normativo que estabelece a disciplina contabilística, o Dec-Lei nº 192/2015, de 11 de setembro, especificamente na norma NCP 26 – Contabilidade e Relato. 
 A presente alteração modificativa tem por objetivo ajustar as dotações de projetos que se encontram inscritos no Plano Plurianual de Investimentos (PPI) aos montantes que se perspetivam na presente data, designadamente: 
 •face à informação transmitida pelo mercado; 
 •do cronograma financeiro resultante dos procedimentos contratuais; 
 •da estimativa decorrente do projeto de execução. 
 Consideramos oportuno assinalar no PPI, na coluna relativa às fontes de financiamento, que a construção do Pavilhão Multiusos é uma obra financiada até ao limite 
de 85%, pelo ITI – Investimentos Territoriais Integrados, CIM Cávado, cuja receita no 
valor de 2.550.000€ (dois milhões e quinhentos e cinquenta mil euros) já consta do orçamento, mas não foi assinalada na respetiva coluna.

**Excerto 10.** [Ata n.º 4 | reunião ordinária | 2025-02-17]
euros) 
 Construção de Piscina Municipal - Galegos de Stª Maria - 4.452.000€ (quatro 
milhões quatrocentos e cinquenta e dois mil euros) 
 Construção de Piscina Municipal – Viatodos - 4.028.000€ (quatro milhões e 
vinte e oito mil euros) 
 O financiamento de cada investimento terá como limite o valor de adjudicação 
no procedimento concursal. 
 Montante: até ao montante máximo de **25.000.000**€; 
 Prazo: até 20 anos após a data de perfeição do contrato; 
 Período de utilização: até 3 anos após a data de perfeição do contrato; 
 Período de carência: 2 anos após a data da perfeição do contrato; 
 Taxa de Juro: As entidades bancárias poderão apresentar, duas modalidades 
de contratar: 
 Taxa de Juro Fixa, correspondente ao indexante acrescida de spread, aplicável 
durante todo o período de vida do contrato. Para efeitos de comparabilidade, deverão 
indicar a fixação da taxa no dia 30 de janeiro de 2025. 
 Taxa de Juro Variável, correspondendo á taxa Euribor a seis meses do início 
do período da contagem de juros, com floor zero, acrescida de spred, e que vigorará, 
durante todo o período de vida do contrato. 
 Os concorrentes podem apresentar proposta para uma ou duas modalidades 
a contratar.

</details>

---

## C14

**Pergunta:** Com que entidades foi aprovada a minuta do protocolo de cooperação para o Serviço de Atendimento e Acompanhamento Social (SAAS) na reunião de 13 de janeiro de 2025?

**Resposta de referência:** Foram aprovadas minutas de protocolo SAAS com quatro entidades: a Associação de Pais e Amigos de Crianças (APAC), o Centro Social da Paróquia de Arcozelo, o Grupo de Acção Social e Cristã (GASC) e o Centro Comunitário Moinhos de Vento (propostas n.º 27 a 30, todas aprovadas por unanimidade).

**Resposta a avaliar:**

> A minuta do protocolo de cooperação para o Serviço de Atendimento e Acompanhamento Social (SAAS) foi aprovada com as seguintes entidades na reunião de 13 de janeiro de 2025:  
> - Grupo de Acção Social e Cristã (GASC) (Ata n.º 1, 2025-01-13);  
> - Associação de Pais e Amigo de Crianças (APAC) (Ata n.º 1, 2025-01-13);  
> - Centro Social da Paróquia de Arcozelo (Ata n.º 1, 2025-01-13);  
> - Centro Comunitário Moinhos de Vento (Ata n.º 1, 2025-01-13).  
> 
> (Ata n.º 1, 2025-01-13)

<details><summary>Excertos recuperados (5)</summary>

**Excerto 1.** [Ata n.º 1 | reunião ordinária | **2025**-01-**13**]
PROPOSTA N.º 29. Minuta do Protocolo de Cooperação para o **Serviço** de 
**Atendimento** e **Acompanhamento** **Social** (SAAS) a celebrar entre o Município de Barcelos e o **Grupo** de **Acção** **Social** e **Cristã** (GASC). 
 A intervenção social desenvolve a sua prática na prevenção e reparação de situações de carência e desigualdades socioeconómicas, de disfunção, exclusão e na vulnerabilidade social, no sentido da integração e promoção comunitária e desenvolvimento 
das capacidades, assegurando especial atenção aos grupos sociais mais vulneráveis. 
 O **Atendimento** e **Acompanhamento** **Social** surge como uma nova lógica de 
intervenção interativa e pluridisciplinar, que implica a mobilização dos recursos do território, a capacidade para construir percursos de vida para a autonomia e com vista à 
inserção social, baseando-se numa relação entre os serviços e os cidadãos de maior proximidade. 
 O exercício de competências pelas autarquias locais no domínio da ação social 
é um fator decisivo de intervenção, conjugando uma resposta de proximidade e mais célere com o desenvolvimento de uma ação social integrada, permitindo criar sinergias entre recursos e as competências existentes na comunidade, integrando perspetivas inovadoras, baseadas na democracia participativa e na introdução de metodologias de planeamento da intervenção social no local.

**Excerto 2.** [Ata n.º 1 | reunião ordinária | **2025**-01-**13**]
PROPOSTA N.º 27. Minuta do Protocolo de Cooperação para o **Serviço** de 
**Atendimento** e **Acompanhamento** **Social** (SAAS) a celebrar entre o Município de Barcelos e a **Associação** de **Pais** e **Amigo** de **Crianças** (APAC). 
 A intervenção social desenvolve a sua prática na prevenção e reparação de situações de carência e desigualdades socioeconómicas, de disfunção, exclusão e na vulnerabilidade social, no sentido da integração e promoção comunitária e desenvolvimento 
das capacidades, assegurando especial atenção aos grupos sociais mais vulneráveis. 

 O **Atendimento** e **Acompanhamento** **Social** surge como uma nova lógica de 
intervenção interativa e pluridisciplinar, que implica a mobilização dos recursos do território, a capacidade para construir percursos de vida para a autonomia e com vista à 
inserção social, baseando-se numa relação entre os serviços e os cidadãos de maior proximidade. 
 O exercício de competências pelas autarquias locais no domínio da ação social 
é um fator decisivo de intervenção, conjugando uma resposta de proximidade e mais célere com o desenvolvimento de uma ação social integrada, permitindo criar sinergias entre recursos e as competências existentes na comunidade, integrando perspetivas inovadoras, baseadas na democracia participativa e na introdução de metodologias de planeamento da intervenção social no local.

**Excerto 3.** [Ata n.º 1 | reunião ordinária | **2025**-01-**13**]
PROPOSTA N.º 28. Minuta do Protocolo de Cooperação para o **Serviço** de 
**Atendimento** e **Acompanhamento** **Social** (SAAS) a celebrar entre o Município de Barcelos e o **Centro** **Social** da **Paróquia** de **Arcozelo**. 

 A intervenção social desenvolve a sua prática na prevenção e reparação de situações de carência e desigualdades socioeconómicas, de disfunção, exclusão e na vulnerabilidade social, no sentido da integração e promoção comunitária e desenvolvimento 
das capacidades, assegurando especial atenção aos grupos sociais mais vulneráveis. 
 O **Atendimento** e **Acompanhamento** **Social** surge como uma nova lógica de 
intervenção interativa e pluridisciplinar, que implica a mobilização dos recursos do território, a capacidade para construir percursos de vida para a autonomia e com vista à 
inserção social, baseando-se numa relação entre os serviços e os cidadãos de maior proximidade. 
 O exercício de competências pelas autarquias locais no domínio da ação social 
é um fator decisivo de intervenção, conjugando uma resposta de proximidade e mais célere com o desenvolvimento de uma ação social integrada, permitindo criar sinergias entre recursos e as competências existentes na comunidade, integrando perspetivas inovadoras, baseadas na democracia participativa e na introdução de metodologias de planeamento da intervenção social no local.

**Excerto 4.** [Ata n.º 1 | reunião ordinária | **2025**-01-**13**]
PROPOSTA N.º 30. Minuta do Protocolo de Cooperação para o **Serviço** de 
**Atendimento** e **Acompanhamento** **Social** (SAAS) a celebrar entre o Município de Barcelos e o **Centro** **Comunitário** **Moinhos** de **Vento**. 
 A intervenção social desenvolve a sua prática na prevenção e reparação de situações de carência e desigualdades socioeconómicas, de disfunção, exclusão e na vulnerabilidade social, no sentido da integração e promoção comunitária e desenvolvimento 
das capacidades, assegurando especial atenção aos grupos sociais mais vulneráveis. 
 O **Atendimento** e **Acompanhamento** **Social** surge como uma nova lógica de 
intervenção interativa e pluridisciplinar, que implica a mobilização dos recursos do território, a capacidade para construir percursos de vida para a autonomia e com vista à 
inserção social, baseando-se numa relação entre os serviços e os cidadãos de maior proximidade. 
 O exercício de competências pelas autarquias locais no domínio da ação social 
é um fator decisivo de intervenção, conjugando uma resposta de proximidade e mais célere com o desenvolvimento de uma ação social integrada, permitindo criar sinergias entre recursos e as competências existentes na comunidade, integrando perspetivas inovadoras, baseadas na democracia participativa e na introdução de metodologias de planeamento da intervenção social no local.

**Excerto 5.** [Ata n.º 4 | reunião ordinária | **2025**-12-22]
PROPOSTA N.º 15. Minuta do Protocolo de Cooperação para o **Serviço** de 
**Atendimento** e **Acompanhamento** **Social** (SAAS) a celebrar entre o Município de Barcelos e a **Associação** de **Pais** e Amigos de **Crianças**. 
 A intervenção social desenvolve a sua prática na prevenção e reparação de situações de carência e desigualdades socioeconómicas, de disfunção, exclusão e na vulnerabilidade social, no sentido da integração e promoção comunitária e desenvolvimento 
das capacidades, assegurando especial atenção aos grupos sociais mais vulneráveis. 
 O **Atendimento** e **Acompanhamento** **Social** surge como uma nova lógica de 
intervenção interativa e pluridisciplinar, que implica a mobilização dos recursos do território, a capacidade para construir percursos de vida para a autonomia e com vista à 
inserção social, baseando-se numa relação entre os serviços e os cidadãos de maior proximidade. 
 O exercício de competências pelas autarquias locais no domínio da ação social 
é um fator decisivo de intervenção, conjugando uma resposta de proximidade e mais célere com o desenvolvimento de uma ação social integrada, permitindo criar sinergias entre recursos e as competências existentes na comunidade, integrando perspetivas inovadoras, baseadas na democracia participativa e na introdução de metodologias de planeamento da intervenção social no local.

</details>

---

## C15

**Pergunta:** Quem presidiu à primeira reunião ordinária da Câmara Municipal de Barcelos do mandato 2025-2029, realizada a 10 de novembro de 2025?

**Resposta de referência:** A reunião foi presidida pelo Presidente da Câmara Municipal, Dr. Mário Constantino Araújo Leite da Silva Lopes.

**Resposta a avaliar:**

> A primeira reunião ordinária da Câmara Municipal de Barcelos do mandato 2025-2029, realizada a 10 de novembro de 2025, foi presidida pelo Dr. Mário Constantino Araújo Leite da Silva Lopes.
> 
> (Ata n.º 1, 2025-11-10)

<details><summary>Excertos recuperados (5)</summary>

**Excerto 1.** [Ata n.º 1 | reunião ordinária | **2025**-11-**10**]
Aos dez dias do mês de novembro do ano de dois mil e vinte e cinco, nesta 
cidade de Barcelos, Edifício dos Paços do Concelho e Sala de Reuniões da Câmara Municipal, compareceram além do Senhor Presidente da Câmara Municipal, Dr. **Mário** **Constantino** **Araújo** **Leite** da **Silva** **Lopes**, os Senhores Vereadores: Dr. Carlos Eduardo Vasconcelos Fernandes Ribeiro dos Reis, Dra. Maria Armandina Félix Vila-Chã Saleiro, Dra. 
Dalva Maria Gomes Machado Rodrigues Amaral, José Paulo Maia Matias, Dr. Nuno Miguel Machado Martins, Eng.º Filipe Emanuel Ramires Pinheiro, Dra. Maria Elisabete Barreto da **Silva**, Dr. Paulo Alexandre Mendes Patrício Ferreira Ralha, Dra. Raquel Manuela 
Carvalho Santos Rego Torres e Dr. Pedro Miguel Baptista Pereira Ferreira. 
 Sendo dezasseis horas e depois de todos haverem ocupado os seus lugares, o 
Senhor Presidente declarou aberta a reunião. 
 PERÍODO DE ANTES DA ORDEM DO DIA 
 O Senhor Presidente da Câmara Municipal começou por cumprimentar todos 
os presentes e renovou os cumprimentos a todas as Senhoras e Senhores Vereadores e a 
toda a nossa equipa de apoio. Desejou um excelente mandato para todos e que as reuniões sejam construtivas, produtivas e que se mantenham num nível de elevação, respeito 
e tolerância que é devido em democracia e que faz todo o sentido que assim aconteça. -- 
 Aproveitou também a oportunidade para dar três notas informativas. 
 A primeira, era a entrega de duas agendas ou dois livros do município, que 
podiam usar para o trabalho diário. 
 cta 
n.º 

da 
Primeira 
Reunião 
Ordinária da Câmara Municipal de 
Barcelos do Mandato dois mil e vinte 
e cinco/dois mil e vinte e nove, 
realizada em dez de novembro de 
dois mil e vinte e cinco. 

 A segunda era sobre a disponibilização de um gabinete para a “oposição”, que 
é o mesmo que existia no mandato anterior, logo à entrada pela porta lateral do edifício 
municipal, do lado esquerdo. 
 A terceira era no sentido de que, em princípio, na próxima reunião, estarão 
disponíveis um telefone e um tablet para cada um, das Sras. e Srs. Vereadores, para poderem fazer o exercício do mandato com as condições mínimas indispensáveis. 
 Acrescentou ainda que era seu desejo que se mantivesse um clima de trabalho 
e de empenho em prol de Barcelos e dos barcelenses. 
 De seguida questionou as Senhoras Vereadoras e os Senhores Vereadores se 
tinham algum assunto para apresentar. 
 A Sra. Vereadora Dra. Armandina Saleiro proferiu a seguinte intervenção: 
 “Sr.

**Excerto 2.** [Ata n.º 20 | reunião ordinária | **2025**-09-29]
Aos vinte e nove dias do mês de setembro do ano de dois mil e vinte e cinco, 
nesta cidade de Barcelos, Edifício dos Paços do Concelho e Sala de Reuniões da Câmara 
Municipal, compareceram além do Senhor Presidente da Câmara Municipal, Dr. **Mário** 
**Constantino** **Araújo** **Leite** da **Silva** **Lopes**, os Senhores Vereadores: Dr. Horácio Rodrigues 
de Oliveira Barra, José Paulo Maia Matias, Professora Doutora Maria Isabel Neves de 
Oliveira, Professora Doutora Mariana Teixeira Baptista de Carvalho, Dr. Alexandre Miguel Gonçalves Maciel, Dr. Carlos Eduardo Vasconcelos Fernandes Ribeiro dos Reis, Dra. 
Maria Armandina Félix Vila-Chã Saleiro, Dr. António Jorge da **Silva** Ribeiro, Maria Elisa 
Azevedo **Leite** Braga e Dra. Anabela Pimenta de Lima Deus Real. 
 Sendo quinze horas e depois de todos haverem ocupado os seus lugares, o 
Senhor Presidente declarou aberta a reunião. 
 PERÍODO DE ANTES DA ORDEM DO DIA 
 O Senhor Presidente da Câmara Municipal começou por cumprimentar todos 
os presentes e congratulou-se pela forma cordial como decorreram as reuniões da Câmara Municipal. 
 De seguida questionou as Senhoras Vereadoras e os Senhores Vereadores se 
tinham algum assunto para apresentar. 
 O Sr. Vereador Dr. Horácio Barra pretendeu usar da palavra e proferiu a seguinte intervenção: 
 “Em primeiro lugar, cumprimentar todos, quer o Sr. Presidente quer os Srs. 
Vereadores da Coligação, quer os demais Vereadores da bancada do PS e o Dr. Alexandre Maciel que é Vereador Independente. 
 cta 
n.º 

da 
Reunião 
Ordinária da Câmara Municipal 
de Barcelos realizada em vinte e 
nove de setembro de dois mil e 
vinte e cinco. 

 Efetivamente, a primeira apreciação positiva deste mandato é a forma elevada como decorreram as reuniões de Câmara e a forma como todos nós devemos fazer 
o melhor por Barcelos, discutimos e votamos mesmo quando não estávamos em concordância. Fizemo-lo acho que com a elevação necessária, com o respeito institucional 
devido e tendo sempre presente e como prioridade a reserva no sentido do interesse 
por Barcelos e da imagem do município, e penso que todos nós nos podemos congratular nesse aspeto. 
 Em segundo lugar, é óbvio que o diga, quero cumprimentar as Sras. Vereadoras que me acompanharam na lista do PS e que fizeram o favor de me confiar a liderança deste grupo e assinalar que em quatro anos mantivemos a solidariedade política 
necessária e uma exemplar uniformidade de critérios de votação sem qualquer desvio 
relativamente a essa orientação.

**Excerto 3.** [Ata n.º 2 | reunião ordinária | **2025**-11-24]
Aos vinte e quatro dias do mês de novembro do ano de dois mil e vinte e cinco, 
nesta cidade de Barcelos, Edifício dos Paços do Concelho e Sala de Reuniões da Câmara 
Municipal, compareceram além do Senhor Presidente da Câmara Municipal, Dr. **Mário** 
**Constantino** **Araújo** **Leite** da **Silva** **Lopes**, os Senhores Vereadores: Dr. Carlos Eduardo 
Vasconcelos Fernandes Ribeiro dos Reis, Dra. Maria Armandina Félix Vila-Chã Saleiro, 
Dra. Dalva Maria Gomes Machado Rodrigues Amaral, José Paulo Maia Matias, Dr. Nuno 
Miguel Machado Martins, Eng.º Filipe Emanuel Ramires Pinheiro, Dra. Maria Elisabete 
Barreto da **Silva**, Dr. Paulo Alexandre Mendes Patrício Ferreira Ralha, Dra. Raquel Manuela Carvalho Santos Rego Torres e Dr. Pedro Miguel Baptista Pereira Ferreira. . 
 Sendo quinze horas e depois de todos haverem ocupado os seus lugares, o 
Senhor Presidente declarou aberta a reunião. 
 PERÍODO DE ANTES DA ORDEM DO DIA 
 O Senhor Presidente da Câmara Municipal começou por cumprimentar todos 
os presentes e transmitiu que tinha três assuntos que gostava de partilhar com os senhores Vereadores. 
 O primeiro foi para propor a introdução na minuta de um voto de homenagem 
ou louvor pelo “50º aniversário do 25 de novembro de 1975”, tal como fizeram nos últimos quatro anos, por ser uma data que consolida a vitória da democracia e da normalidade constitucional em Portugal. 
 O Sr. Vereador do partido CHEGA, Dr. Paulo Ralha, mencionou que também 
tinha uma proposta no mesmo sentido. 
 cta 
n.º 

da 
Reunião 
Ordinária da Câmara Municipal de 
Barcelos, do Mandato dois mil e vinte 
e cinco/dois mil e vinte e nove, 
realizada em vinte e quatro de 
novembro de dois mil e vinte e cinco. 

 O Sr. Presidente referiu que seria melhor ler as duas propostas e depois faziam 
um acerto no texto, se necessário. 
 Depois de efetuada a leitura da proposta apresentada pelo Sr. Presidente da 
Câmara Municipal, todos concordaram com o seu teor e foi aprovado, por unanimidade, 
a introdução da mesma no último ponto da Ordem de Trabalhos, à qual foi atribuído o 
número trinta e oito. 
 A proposta foi subscrita por todos os Senhores Vereadores.

**Excerto 4.** [Ata n.º 2 | reunião ordinária | **2025**-01-20]
Aos vinte dias do mês de janeiro do ano de dois mil e vinte e cinco, nesta cidade de Barcelos, Edifício dos Paços do Concelho e Sala de Reuniões da Câmara Municipal, compareceram além do Senhor Presidente da Câmara Municipal, Dr. **Mário** **Constantino** **Araújo** **Leite** da **Silva** **Lopes**, os Senhores Vereadores: Dr. Horácio Rodrigues de 
Oliveira Barra, José Paulo Maia Matias, Dra. Mariana Teixeira Baptista de Carvalho, Dr. 
Alexandre Miguel Gonçalves Maciel, Dr. Carlos Eduardo Vasconcelos Fernandes Ribeiro 
dos Reis, Dra. Maria Armandina Félix Vila-Chã Saleiro, Dr. António Jorge da **Silva** Ribeiro, Maria Elisa Azevedo **Leite** Braga e Dra. Anabela Pimenta de Lima Deus Real. 
 Faltou à presente reunião a Sra. Vereadora Professora Doutora Maria Isabel 
Neves de Oliveira, que comunicou a razão da sua ausência, tendo o Sr. Presidente da 
Câmara Municipal justificado a respetiva falta. 
 Sendo quinze horas e quinze minutos e depois de todos haverem ocupado os 
seus lugares, o Senhor Presidente declarou aberta a reunião. 
 PERÍODO DE ANTES DA ORDEM DO DIA 
 Iniciado o período de antes da ordem do dia, o Sr. Presidente da Câmara Municipal cumprimentou todos os presentes e questionou as Sras. Vereadoras e os Srs. Vereadores se tinham alguma questão para colocar. 
 Usou da palavra o Sr. Vereador Dr. Alexandre Maciel para parabenizar o executivo municipal, em especial a Sra. Vereadora Maria Elisa Braga, pelo sucesso obtido na 
realização da iluminação de Natal que, mais uma vez, pela sua atratividade, trouxe à 
nossa cidade um elevado número de visitantes. 
 O Sr. Presidente da Câmara agradeceu a referência formulada pelo Sr. Vereador. 
 cta 
n.º 

da 
Reunião 
Ordinária da Câmara Municipal 
de Barcelos realizada em vinte de 
janeiro de dois mil e vinte e cinco. -

 Não havendo mais intervenções o Senhor Presidente da Câmara Municipal 
prosseguiu com a apreciação dos assuntos constantes da ordem do dia. 
 - ORDEM DO DIA:

**Excerto 5.** [Ata n.º 1 | reunião ordinária | **2025**-11-**10**]
a seu desejo que se mantivesse um clima de trabalho 
e de empenho em prol de Barcelos e dos barcelenses. 
 De seguida questionou as Senhoras Vereadoras e os Senhores Vereadores se 
tinham algum assunto para apresentar. 
 A Sra. Vereadora Dra. Armandina Saleiro proferiu a seguinte intervenção: 
 “Sr. Presidente, se me permite, vou desejar também um bom mandato, como 
o Sr. Presidente disse, com elevação e com respeito democrático a bem de Barcelos e dos 
barcelenses”. 
 O Sr. Presidente da Câmara Municipal anuiu e agradeceu as palavras da Sra. 
Vereadora. 
 O Sr. Vereador Dr. Paulo Ralha também fez a seguinte intervenção: 
 “Sr. Presidente, a minha intervenção é para reiterar as palavras de um clima 
cordial e construtivo para o bem de Barcelos e dos barcelenses e que os trabalhos corram 
da melhor forma possível.”. 
 Não havendo mais intervenções, o Senhor Presidente prosseguiu com a 
apreciação dos assuntos constantes da ordem do dia. 
 - ORDEM DO DIA:

</details>

---

## C16

**Pergunta:** Que vereadores votaram contra a minuta do contrato interadministrativo de delegação de competências com a CIM Cávado sobre o serviço público de transporte de passageiros, na reunião de 14 de abril de 2025?

**Resposta de referência:** Votaram contra os vereadores do Partido Socialista Dr. Horácio Barra, Prof.ª Doutora Isabel Oliveira e Dra. Armandina Saleiro. A proposta n.º 20 foi aprovada por maioria.

**Resposta a avaliar:**

> Com base nas atas fornecidas, **não é possível determinar quais vereadores votaram contra a minuta do contrato interadministrativo de delegação de competências com a CIM Cávado**.
> 
> ### Justificação:
> - As atas mencionam **deliberações da Câmara Municipal de Barcelos** e **decisões do Conselho Intermunicipal da CIM Cávado**, mas **não incluem qualquer registo de votações individuais** (por exemplo, "Voto contra", "Voto a favor", "Abstenção").
> - A ata refere-se a uma **reunião ordinária** onde foram discutidos e aprovados vários pontos, incluindo a delegação de competências, a preparação de procedimentos e a prorrogação de contratos.
> - Embora seja mencionado que a **Câmara Municipal de Barcelos** tomou uma decisão sobre a delegação de competências (por exemplo, a decisão de contratar um serviço público municipal), **não é especificado quem votou a favor ou contra**.
> - Da mesma forma, embora a **CIM Cávado** tenha tomado decisões sobre a contratação de concessões e a preparação de procedimentos futuros, **não há registo de votações individuais**.
> 
> ### Conclusão:
> As atas fornecidas **não contêm informações sobre os vereadores que votaram contra** a minuta do contrato interadministrativo de delegação de competências. Portanto, **não é possível responder à pergunta com base nos dados disponíveis**.
> 
> > ✅ **Resposta: Não é possível determinar quais vereadores votaram contra a minuta do contrato interadministrativo de delegação de competências com a CIM Cávado na reunião de 14 de abril de 2025.**

<details><summary>Excertos recuperados (5)</summary>

**Excerto 1.** [Ata n.º 8 | reunião ordinária | **2025**-04-**14**]
os municípios 
de Amares, Esposende, Vila Verde e Terras de Bouro, delegaram na CIM do **Cávado** as 
suas competências enquanto autoridade de transportes dos serviços públicos de passageiros municipais. 
 A CIM do **Cávado**, no exercício das competências próprias relativas ao serviço 
público de transporte de passageiros intermunicipal e das competências que lhe foram 
delegadas pelos municípios referidos em G), por deliberação do **Conselho** **Intermunicipal**, de 4/11/2020, tomou a decisão de contratar para o lançamento do concurso público 
internacional da exploração do serviço público de transporte de passageiros por modo 
rodoviário na região da CIM do **Cávado**, abrangendo dois lotes. 

 No seguimento do concurso referido no considerando H), a CIM do **Cávado**, 
em 9/05/2022, celebrou dois contratos de concessão, com a Mov **Cávado**, Transportes e 
Mobilidade I, Lda., para o lote 1, e com a Transdev & Avic **Cávado**, Lda., para o lote 2, 
pelos quais foram atribuídas a concessão da exploração do serviço público de transporte 
de passageiros por modo rodoviário na região da CIM do **Cávado**. 
 Os dois contratos de concessão referidos no considerando I) cessam em 
31/12/2027.

**Excerto 2.** [Ata n.º 8 | reunião ordinária | **2025**-04-**14**]
al e territorial, potenciando o crescimento económico do território da CIM **Cávado** e 
do Município de Barcelos. 
 Que se aproxima o termo dos contratos de serviço público de transporte de 
passageiros. 
 Os procedimentos de contratação do serviço público de transporte de passageiros por modo rodoviário são complexos e morosos, torna-se necessário dar início à 
preparação dos procedimentos, a desencadear pela CIM **Cávado**, que estarão na base da 
prestação do serviço público de transporte imediatamente após a cessação dos contratos 
que estão atualmente em vigor, considerando a realidade e propósito descrito em O). 
 Para que isso seja possível, torna-se necessário que o Município de Barcelos 
delegue, na CIM **Cávado**, as suas competências relacionadas com o serviço público de 
transporte de passageiros.

**Excerto 3.** [Ata n.º 8 | reunião ordinária | **2025**-04-**14**]
público de transporte de passageiros disponibilizado à população dos 
respetivos territórios e nas melhores condições financeiras possíveis, tanto para os utentes, como para o próprio erário público. 
 A melhoria e otimização do serviço público de transporte de passageiros, designadamente, com ganhos de eficiência e de eficácia, é alcançada, entendem as Partes, 
(CIM **Cávado** e Município de Barcelos) por via da integração, no(s) novo(s) contrato(s) a 
celebrar, das duas redes atualmente existentes numa única rede, aproveitando, dessa 
forma e designadamente, os ganhos de escala daí decorrentes, ao nível, designadamente, 
da promoção da intermodalidade, otimização de recursos humanos, tecnológicos, financeiros, uniformização/harmonização de procedimentos. 

 Essa melhoria e otimização do serviço público de transporte de passageiros é, 
também, alcançada pela capacitação da CIM **Cávado** enquanto autoridade de transportes, simultaneamente responsável pelo planeamento e gestão das redes de transportes e 
infraestruturas de âmbito intermunicipal e municipal, favorecendo, assim, a acessibilidade e a intermodalidade do sistema de mobilidade e transportes, bem como a coesão 
social e territorial, potenciando o crescimento económico do território da CIM **Cávado** e 
do Município de Barcelos. 
 Que se aproxima o termo dos contratos de serviço público de transporte de 
passageiros.

**Excerto 4.** [Ata n.º 8 | reunião ordinária | **2025**-04-**14**]
to em O). 
 Para que isso seja possível, torna-se necessário que o Município de Barcelos 
delegue, na CIM **Cávado**, as suas competências relacionadas com o serviço público de 
transporte de passageiros. 
 O contrato referido em L) vigora até 31/12/**2025**, podendo o mesmo ser prorrogado pelo período de 1 (um) ano, por acordo das partes; a delegação de competências 
(do Município de Barcelos na CIM **Cávado**) será gradual, ocorrendo em duas fases: numa 
primeira fase, o Município de Barcelos delega as competências necessárias à abertura, 
tramitação e decisão dos procedimentos referidos em R), incluindo, naturalmente, as 
competências relativas ao planeamento, assim como a celebração do respetivo contrato 
de serviço público de transporte de passageiros (no seguimento dos referidos procedimentos), mantendo o Município de Barcelos, na sua esfera e até à celebração do referido 
contrato de serviço público [no seguimento dos procedimentos referidos no considerando R)] , as competências que lhe estão subjacentes ao contrato referido em L)], designadamente, as relativas à exploração do serviço público de transporte de passageiros; 
numa segunda fase, com a celebração do contrato de serviço público no seguimento dos 

procedimentos referidos no considerando R), são delegadas as restantes competências 
previstas no presente contrato, relativas ao serviço público de transporte de passageiros.

**Excerto 5.** [Ata n.º 8 | reunião ordinária | **2025**-04-**14**]
ssão da exploração do serviço público de transporte 
de passageiros por modo rodoviário na região da CIM do **Cávado**. 
 Os dois contratos de concessão referidos no considerando I) cessam em 
31/12/2027. 
 O Município de Barcelos, no exercício das competências próprias relativas ao 
serviço público de transporte de passageiros municipal, por deliberação da Câmara Municipal, de […], tomou a decisão de contratar para o lançamento do concurso público 
internacional para a prestação do serviço público de transporte rodoviário regular de 
passageiros no concelho de Barcelos. 
 No seguimento do concurso referido no considerando K), o Município de Barcelos, em 16/07/2021, celebrou, com a Minho Bus – Transporte do Minho, Sociedade 
Unipessoal, Lda., um contrato de aquisição de serviço público de transporte rodoviário 
regular de passageiros no concelho de Barcelos. 
 O contrato referido no considerando L) cessa em 31/12/**2025**, podendo o 
mesmo ser prorrogado pelo período de 1 (um) ano, por acordo das partes; 
 A CIM do **Cávado** e o Município de Barcelos, no cumprimento das suas atribuições e na qualidade de autoridades de transportes, estão empenhadas em melhorar e 
otimizar o serviço público de transporte de passageiros disponibilizado à população dos 
respetivos territórios e nas melhores condições financeiras possíveis, tanto para os utentes, como para o próprio erário público.

</details>

---

## C17

**Pergunta:** A proposta de atualização das tarifas dos serviços de água e saneamento para 2025, discutida na reunião de 13 de janeiro de 2025, foi aprovada por unanimidade?

**Resposta de referência:** Não. A proposta n.º 46 (atualização das tarifas em 2,07% para 2025) foi aprovada por maioria, com os votos contra dos vereadores do Partido Socialista Dr. Horácio Barra, Prof.ª Doutora Isabel Oliveira e Dra. Armandina Saleiro.

**Resposta a avaliar:**

> Não, a proposta de atualização das tarifas dos serviços de água e saneamento para 2025, discutida na reunião de 13 de janeiro de 2025, **não foi aprovada por unanimidade**.
> 
> Embora a proposta tenha sido **aprovada por maioria**, com os votos contra dos Srs. Vereadores do Partido Socialista (Dr. Horácio Barra, Prof. Doutora Isabel Oliveira e Dra. Armandina Saleiro), conforme indicado no **Excerto 6**:
> 
> > "Deliberado, por maioria, com a abstenção dos Srs. Vereadores do Partido Socialista, Dr. Horácio Barra, Professora Doutora Isabel Oliveira e Dra. Armandina Saleiro, aprovar a presente proposta."
> 
> Isto significa que a proposta foi aprovada, mas **não por unanimidade**, pois houve oposição dos vereadores do Partido Socialista.

<details><summary>Excertos recuperados (10)</summary>

**Excerto 1.** [Ata n.º 1 | reunião ordinária | **2025**-01-**13**]
PROPOSTA N.º 46. Atualização das Tarifas em 2,07% para os Serviços de 
Água e Saneamento para **2025**. 
 A Águas de Barcelos, S.A. (ADB) remeteu à Concedente proposta de revisão 
tarifário para o ano de **2025**, relativo às tarifas de água e saneamento, de acordo com a 
cláusula 68ª do terceiro aditamento ao contrato de "Concessão da exploração e gestão dos 
serviços públicos municipais de abastecimento de água e saneamento do Concelho de 
Barcelos" celebrado em 16/11/2023. 
 Nos termos do nº 4 da Cláusula atrás referida, a proposta foi submetida a parecer da ERSAR, tendo sido emitido parecer favorável apontando, no entanto, pequenas 
correções de arredondamento e algumas desconformidades a ter em conta numa futura 
revisão contratual. 
 Considerando a proposta de revisão tarifária para o ano de **2025**, verifica-se 
que a estrutura tarifária proposta cumpre o Anexo 2 (Tarifário Revisto) do Contrato de 
Concessão, sendo que a metodologia utilizada na proposta de atualização tarifária cumpre o previsto na cláusula 68ª do referido Contrato. 
 Do exposto proponho, à Ex.ma Câmara Municipal que delibere aprovar o seguinte: 
 - Uma atualização das tarifas em 2,07% para os serviços de água e saneamento 
para **2025**, de acordo com o tarifário em anexo. 
 Barcelos, 08 de janeiro de **2025**. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 **Deliberado**, por maioria, com os votos contra dos Srs. **Vereadores** do **Partido** 
**Socialista**, Dr. **Horácio** **Barra**, **Prof**. **Doutora** **Isabel** **Oliveira** e Dra.

**Excerto 2.** [Ata n.º 3 | reunião ordinária | **2025**-12-09]
PROPOSTA N.º 27. Atualização das Tarifas em 2,86% para os Serviços de 
Água e Saneamento para 2026. 
 A Águas de Barcelos, S.A. (ADB) remeteu à Concedente proposta de revisão 
tarifária para o ano de 2026, relativo às tarifas de água e saneamento, de acordo com a 
cláusula 68ª do terceiro aditamento ao contrato de "Concessão da exploração e gestão dos 
serviços públicos municipais de abastecimento de água e saneamento do Concelho de 
Barcelos" celebrado em 16/11/2023. 
 Nos termos do nº 4 da Cláusula atrás referida, a proposta foi submetida a parecer da ERSAR, tendo sido emitido parecer favorável apontando, no entanto, pequenas 
correções de arredondamento e algumas desconformidades a ter em conta numa futura 
revisão contratual. 
 Considerando a proposta de revisão tarifária para o ano de 2026, verifica-se 
que a estrutura tarifária proposta cumpre o Anexo 2 (Tarifário Revisto) do Contrato de 
Concessão, sendo que a metodologia utilizada na proposta de atualização tarifária cumpre o previsto na cláusula 68ª do referido Contrato. 
 Do exposto, submeto à apreciação e votação da Ex.ma Câmara Municipal: 
- Uma atualização das tarifas em 2,86% para os serviços de água e saneamento para 2026, 
de acordo com o tarifário em anexo. 
 Barcelos, 03 de dezembro de **2025**. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 **Deliberado**, por maioria, com os votos contra dos Srs. **Vereadores** do **Partido** 
**Socialista**, Dra. **Armandina** **Saleiro**, Dr. Nuno Martins e Dra.

**Excerto 3.** [Ata n.º **13** | reunião ordinária | **2025**-06-16]
ção e aprovação de um Regulamento Municipal para a Atribuição da Tarifa Especial para Consumidores Não Domésticos de Natureza Social nos Serviços de Abastecimento de Água e Recolha de Águas Residuais. 
 Contudo, a concessão deste apoio tem subjacente a apresentação de pedido 
por parte dos clientes finais não domésticos, o qual é objeto, conjuntamente com a demais 
documentação instrutória, de apreciação pela Divisão da Ação Social e Saúde do Município, que aufere do preenchimento ou não dos requisitos legais e regulamentares. 
 Assim, em face do exposto, e no uso das competências legalmente cometidas 
às autarquias locais, em particular do disposto no artigo 7.º do citado Regulamento Municipal, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 A atribuição da Tarifa Especial para os “Consumidores Não Domésticos de 
Natureza Social nos Serviços de Abastecimento de Águas e Recolha de Águas Residuais”, 
identificados no documento anexo à presente proposta. 
 Barcelos, 11 de junho de **2025**. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 **Deliberado**, por unanimidade, aprovar a presente proposta.

**Excerto 4.** [Ata n.º 20 | reunião ordinária | **2025**-09-29]
ho 
**2025** 
 Famílias Numerosas 

 Atribuições 
 - Registo n.º 53470/**2025** EXT – N.º Cliente ADB: 53007 
 - Registo nº 50918/**2025** EXT – Nº Cliente ADB: 13358 – Retroatividade a agosto 
**2025** 
 Renovações 
 - Registo nº 54059/**2025** EXT – Nº Cliente ADB: 62228 
 Barcelos, 24 de setembro de **2025**. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 **Deliberado**, por unanimidade, aprovar a presente proposta. 

 PROPOSTA N. 29. Atribuição da Tarifa Especial para Consumidores Não 
Domésticos de Natureza Social nos Serviços de Abastecimento de Água e Recolha de 
Águas Residuais (Registo n.º 21164/**2025**). 
 Considerando que os Municípios dispõem de atribuições especificas no domínio da ação social, ambiente, saneamento básico e defesa do consumidor, atestam as alíneas h), k) e l) do n.º 2 do artigo 23.º do Anexo I da Lei n.º 75/2023, de 12 de setembro 
(Lei das Autarquias Locais). 
 Considerando que o Município de Barcelos tem tido um papel relevante em 
matérias de coesão social, através da prossecução de políticas integradoras.

**Excerto 5.** [Ata n.º 3 | reunião ordinária | **2025**-12-09]
cer da ERSAR. 
 Barcelos, 09 de dezembro de **2025**. 
 Os vereadores eleitos pelo **Partido** **Socialista**, 
 **Armandina** **Saleiro** 
 Nuno Martins 
 Raquel Torres.” 
 O Sr. Presidente da Câmara Municipal e os Srs. **Vereadores** eleitos pela Coligação “Barcelos Mais Futuro” também fizeram a seguinte declaração de voto: 
 “1- Votamos favoravelmente esta proposta porque é a expressão do Acordo 
celebrado em 2023 e este aumento apenas é o ajustamento tarifário que resulta exclusivamente da aplicação da fórmula prevista no Contrato de Concessão, fórmula essa 
que reflete a variação do custo da água em alta (de acordo com a comunicação enviada 
pela empresa Águas do Norte) e evolução do índice de preços no consumidor entre 
Agosto de 2024 e Agosto de **2025** (informação pública do INE). 
 2 - Este mecanismo automático garante que as tarifas acompanham apenas 
os aumentos efetivos dos custos, traduzindo-se em 2026 num acréscimo estimado de 
apenas 0,02 cêntimos/dia para um consumidor médio (10 m3). 
 3 – Lamentamos a demagogia do **Partido** **Socialista** relativamente a esta matéria, quando, para além de não ter resolvido o problema em tempo, apresentou uma 
proposta em 2018 que aumentava, aí sim, de uma forma absolutamente gigantesca, o 
valor das tarifas, chegando a 2029 com o aumento real de mais de 90% do valor da tarifa. 

 4 – O aumento anual com o rigor que a fórmula indica é o expectável para 
todos os bens e serviços, ou seja, a água, luz, gás, etc. .

**Excerto 6.** [Ata n.º 1 | reunião ordinária | **2025**-01-**13**]
IVA incluído à taxa legal em vigor, para 
liquidação. 
 Barcelos, 08 de janeiro de **2025**. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 **Deliberado**, por maioria, com a abstenção dos Srs. **Vereadores** do **Partido** 
**Socialista**, Dr. **Horácio** **Barra**, **Professora** **Doutora** **Isabel** **Oliveira** e Dra. **Armandina** **Saleiro**, aprovar a presente proposta.

**Excerto 7.** [Ata n.º **13** | reunião ordinária | **2025**-06-16]
PROPOSTA N.º 9. Atribuição da Tarifa Especial para Consumidores Não 
Domésticos de Natureza Social nos Serviços de Abastecimento de Água e Recolha de 
Águas Residuais (Registo n.º 12599/**2025**). 
 Considerando que os Municípios dispõem de atribuições especificas no domínio da ação social, ambiente, saneamento básico e defesa do consumidor, atestam as alíneas h), k) e l) do n.º 2 do artigo 23.º do Anexo I da Lei n.º 75/2023, de 12 de setembro 
(Lei das Autarquias Locais. 

 Considerando que o Município de Barcelos tem tido um papel relevante em 
matérias de coesão social, através da prossecução de políticas integradoras. Em linha com 
esta política social, complementando os apoios já existentes por parte do município de 
Barcelos, faz todo o sentido que se estabeleça um regime de atribuição de tarifa especial 
para Consumidores Não Domésticos de Natureza Social nos Serviços de Abastecimento 
de Água e Recolha de Águas Residuais, em linha com o disposto no Decreto-Lei n.º 
174/2017, de 05 de dezembro e a Recomendação n.º 02/2018 da Entidade Reguladora dos 
Serviços de Água e Resíduos. 
 O Município de Barcelos promoveu a elaboração e aprovação de um Regulamento Municipal para a Atribuição da Tarifa Especial para Consumidores Não Domésticos de Natureza Social nos Serviços de Abastecimento de Água e Recolha de Águas Residuais.

**Excerto 8.** [Ata n.º 2 | reunião ordinária | **2025**-01-20]
PROPOSTA N.º **13**. Atribuição da Tarifa Especial para Consumidores Domésticos. 
 Considerando que os Municípios dispõem de atribuições especificas no domínio da ação social, ambiente, saneamento básico e defesa do consumidor, atestam as alíneas h), k) e l) do n.º 2 do artigo 23.º do Anexo I da Lei n.º 75/2023, de 12 de setembro 
(Lei das Autarquias Locais. 
 Considerando o atual contexto vivenciado pelas famílias, bem como, os custos 
inerentes às tarifas, surge a implementação dos tarifários especiais como medidas de 
apoio às famílias, em especial, às que se encontram em situação de vulnerabilidade económica/ e/ou famílias numerosas, de forma a contribuir para o equilíbrio orçamental 
das mesmas. 
 Considerando que, no âmbito das suas atribuições, é preocupação do Município continuar a criar respostas sociais que contribuam para uma maior justiça e coesão 
social, o Município promoveu com a ADB – Águas de Barcelos, S.A. a elaboração de um 

protocolo de Tarifário Especial aos Consumidores Domésticos que tem por objeto a definição das regras de apoio para os Utilizadores Domésticos que qualifiquem como Famílias Carenciadas e/ou Famílias Numerosas, residentes no concelho de Barcelos.

**Excerto 9.** [Ata n.º **13** | reunião ordinária | **2025**-06-16]
PROPOSTA N.º 8. Atribuição da Tarifa Especial para Consumidores Domésticos (Registo n.º 12597/**2025**). 
 Considerando que os Municípios dispõem de atribuições especificas no domínio da ação social, ambiente, saneamento básico e defesa do consumidor, atestam as alíneas h), k) e l) do n.º 2 do artigo 23.º do Anexo I da Lei n.º 75/2023, de 12 de setembro 
(Lei das Autarquias Locais. 
 Considerando o atual contexto vivenciado pelas famílias, bem como, os custos 
inerentes às tarifas, surge a implementação dos tarifários especiais como medidas de 

apoio às famílias, em especial, às que se encontram em situação de vulnerabilidade económica/ e/ou famílias numerosas, de forma a contribuir para o equilíbrio orçamental 
das mesmas. 
 Considerando que, no âmbito das suas atribuições, é preocupação do Município continuar a criar respostas sociais que contribuam para uma maior justiça e coesão 
social, o Município promoveu com a ADB – Águas de Barcelos, S.A. a elaboração de um 
protocolo de Tarifário Especial aos Consumidores Domésticos que tem por objeto a definição das regras de apoio para os Utilizadores Domésticos que qualifiquem como Famílias Carenciadas e/ou Famílias Numerosas, residentes no concelho de Barcelos.

**Excerto 10.** [Ata n.º 17 | reunião ordinária | **2025**-08-04]
ção e aprovação de um Regulamento Municipal para a Atribuição da Tarifa Especial para Consumidores Não Domésticos de Natureza Social nos Serviços de Abastecimento de Água e Recolha de Águas Residuais. 
 Contudo, a concessão deste apoio tem subjacente a apresentação de pedido 
por parte dos clientes finais não domésticos, o qual é objeto, conjuntamente com a demais 

documentação instrutória, de apreciação pela Divisão da Ação Social e Saúde do Município, que aufere do preenchimento ou não dos requisitos legais e regulamentares. 
 Assim, em face do exposto, e no uso das competências legalmente cometidas 
às autarquias locais, em particular do disposto no artigo 7.º do citado Regulamento Municipal, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 A Atribuição da Tarifa Especial para os seguintes Consumidores Não Domésticos de Natureza Social nos Serviços de Abastecimento de Águas e Recolha de Águas 
Residuais: 
 - Registo Nº 21783/2025EXT - Cliente ABD 1201547. 
 - Registo Nº 35620/2025EXT - Cliente ABD 1200889 – com efeito retroativo a 
junho de **2025**. 
 Barcelos, 30 de julho de **2025**. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 **Deliberado**, por unanimidade, aprovar a presente proposta.

</details>

---

## C18

**Pergunta:** Que vereadores votaram contra a minuta do contrato interadministrativo de delegação de competências com a CIM Cávado sobre o serviço público de transporte de passageiros, na reunião de 14 de abril de 2025?

**Resposta de referência:** Votaram contra os vereadores do Partido Socialista Dr. Horácio Barra, Prof.ª Doutora Isabel Oliveira e Dra. Armandina Saleiro. A proposta n.º 20 foi aprovada por maioria.

**Resposta a avaliar:**

> A informação não consta das atas fornecidas.

<details><summary>Excertos recuperados (5)</summary>

**Excerto 1.** [Ata n.º 8 | reunião ordinária | 2025-04-14]
os municípios 
de Amares, Esposende, Vila Verde e Terras de Bouro, delegaram na CIM do Cávado as 
suas competências enquanto autoridade de transportes dos serviços públicos de passageiros municipais. 
 A CIM do Cávado, no exercício das competências próprias relativas ao serviço 
público de transporte de passageiros intermunicipal e das competências que lhe foram 
delegadas pelos municípios referidos em G), por deliberação do Conselho Intermunicipal, de 4/11/2020, tomou a decisão de contratar para o lançamento do concurso público 
internacional da exploração do serviço público de transporte de passageiros por modo 
rodoviário na região da CIM do Cávado, abrangendo dois lotes. 

 No seguimento do concurso referido no considerando H), a CIM do Cávado, 
em 9/05/2022, celebrou dois contratos de concessão, com a Mov Cávado, Transportes e 
Mobilidade I, Lda., para o lote 1, e com a Transdev & Avic Cávado, Lda., para o lote 2, 
pelos quais foram atribuídas a concessão da exploração do serviço público de transporte 
de passageiros por modo rodoviário na região da CIM do Cávado. 
 Os dois contratos de concessão referidos no considerando I) cessam em 
31/12/2027.

**Excerto 2.** [Ata n.º 8 | reunião ordinária | 2025-04-14]
al e territorial, potenciando o crescimento económico do território da CIM Cávado e 
do Município de Barcelos. 
 Que se aproxima o termo dos contratos de serviço público de transporte de 
passageiros. 
 Os procedimentos de contratação do serviço público de transporte de passageiros por modo rodoviário são complexos e morosos, torna-se necessário dar início à 
preparação dos procedimentos, a desencadear pela CIM Cávado, que estarão na base da 
prestação do serviço público de transporte imediatamente após a cessação dos contratos 
que estão atualmente em vigor, considerando a realidade e propósito descrito em O). 
 Para que isso seja possível, torna-se necessário que o Município de Barcelos 
delegue, na CIM Cávado, as suas competências relacionadas com o serviço público de 
transporte de passageiros.

**Excerto 3.** [Ata n.º 8 | reunião ordinária | 2025-04-14]
público de transporte de passageiros disponibilizado à população dos 
respetivos territórios e nas melhores condições financeiras possíveis, tanto para os utentes, como para o próprio erário público. 
 A melhoria e otimização do serviço público de transporte de passageiros, designadamente, com ganhos de eficiência e de eficácia, é alcançada, entendem as Partes, 
(CIM Cávado e Município de Barcelos) por via da integração, no(s) novo(s) contrato(s) a 
celebrar, das duas redes atualmente existentes numa única rede, aproveitando, dessa 
forma e designadamente, os ganhos de escala daí decorrentes, ao nível, designadamente, 
da promoção da intermodalidade, otimização de recursos humanos, tecnológicos, financeiros, uniformização/harmonização de procedimentos. 

 Essa melhoria e otimização do serviço público de transporte de passageiros é, 
também, alcançada pela capacitação da CIM Cávado enquanto autoridade de transportes, simultaneamente responsável pelo planeamento e gestão das redes de transportes e 
infraestruturas de âmbito intermunicipal e municipal, favorecendo, assim, a acessibilidade e a intermodalidade do sistema de mobilidade e transportes, bem como a coesão 
social e territorial, potenciando o crescimento económico do território da CIM Cávado e 
do Município de Barcelos. 
 Que se aproxima o termo dos contratos de serviço público de transporte de 
passageiros.

**Excerto 4.** [Ata n.º 8 | reunião ordinária | 2025-04-14]
to em O). 
 Para que isso seja possível, torna-se necessário que o Município de Barcelos 
delegue, na CIM Cávado, as suas competências relacionadas com o serviço público de 
transporte de passageiros. 
 O contrato referido em L) vigora até 31/12/2025, podendo o mesmo ser prorrogado pelo período de 1 (um) ano, por acordo das partes; a delegação de competências 
(do Município de Barcelos na CIM Cávado) será gradual, ocorrendo em duas fases: numa 
primeira fase, o Município de Barcelos delega as competências necessárias à abertura, 
tramitação e decisão dos procedimentos referidos em R), incluindo, naturalmente, as 
competências relativas ao planeamento, assim como a celebração do respetivo contrato 
de serviço público de transporte de passageiros (no seguimento dos referidos procedimentos), mantendo o Município de Barcelos, na sua esfera e até à celebração do referido 
contrato de serviço público [no seguimento dos procedimentos referidos no considerando R)] , as competências que lhe estão subjacentes ao contrato referido em L)], designadamente, as relativas à exploração do serviço público de transporte de passageiros; 
numa segunda fase, com a celebração do contrato de serviço público no seguimento dos 

procedimentos referidos no considerando R), são delegadas as restantes competências 
previstas no presente contrato, relativas ao serviço público de transporte de passageiros.

**Excerto 5.** [Ata n.º 8 | reunião ordinária | 2025-04-14]
ssão da exploração do serviço público de transporte 
de passageiros por modo rodoviário na região da CIM do Cávado. 
 Os dois contratos de concessão referidos no considerando I) cessam em 
31/12/2027. 
 O Município de Barcelos, no exercício das competências próprias relativas ao 
serviço público de transporte de passageiros municipal, por deliberação da Câmara Municipal, de […], tomou a decisão de contratar para o lançamento do concurso público 
internacional para a prestação do serviço público de transporte rodoviário regular de 
passageiros no concelho de Barcelos. 
 No seguimento do concurso referido no considerando K), o Município de Barcelos, em 16/07/2021, celebrou, com a Minho Bus – Transporte do Minho, Sociedade 
Unipessoal, Lda., um contrato de aquisição de serviço público de transporte rodoviário 
regular de passageiros no concelho de Barcelos. 
 O contrato referido no considerando L) cessa em 31/12/2025, podendo o 
mesmo ser prorrogado pelo período de 1 (um) ano, por acordo das partes; 
 A CIM do Cávado e o Município de Barcelos, no cumprimento das suas atribuições e na qualidade de autoridades de transportes, estão empenhadas em melhorar e 
otimizar o serviço público de transporte de passageiros disponibilizado à população dos 
respetivos territórios e nas melhores condições financeiras possíveis, tanto para os utentes, como para o próprio erário público.

</details>

---

## C19

**Pergunta:** Em que reunião foi aprovada pela primeira vez a contratação do empréstimo bancário de médio e longo prazo, até ao limite de 25.000.000 €, para financiar diversos investimentos do PPI?

**Resposta de referência:** Foi aprovada pela primeira vez na reunião ordinária de 17 de fevereiro de 2025 (ata n.º 4, proposta n.º 12), por maioria, com a abstenção dos vereadores do Partido Socialista. A Assembleia Municipal aprovou-a depois, a 24 de fevereiro de 2025.

**Resposta a avaliar:**

> A informação não consta das atas fornecidas. (Ata n.º 4, 2025-02-17; Ata n.º 9, 2025-04-22; Ata n.º 12, 2025-05-26)

<details><summary>Excertos recuperados (5)</summary>

**Excerto 1.** [Ata n.º 9 | reunião extraordinária | 2025-04-22]
PROPOSTA N.º 3. Contratação de empréstimo bancário de médio e longo 
prazo, até ao limite de 25.000.000€ para financiamento de diversos investimentos do 
PPI. 
 Na sequência da aprovação da

**Excerto 2.** [Ata n.º 12 | reunião ordinária | 2025-05-26]
PROPOSTA N.º 24. Aprovação da Minuta de Contrato para a Contratação 
de empréstimo bancário de médio e longo prazo, até ao limite de 25.000.000€ para financiamento de diversos investimentos do PPI. 
 Sob proposta do Órgão Executivo, aprovada em reunião de 17.02.2025, foi submetida à Assembleia Municipal um pedido de autorização para a contratação de um empréstimo bancário, até ao limite de 25.000.000€, para financiar um conjunto de investimentos enumerados na referida proposta. 
 O Órgão Deliberativo deliberou favoravelmente a proposta apresentada, em 
sessão de 24.02.2025, conforme certidão que faz parte do processo. 
 Na sequência da análise das diversas propostas, o júri formulou um projeto de 
decisão, no sentido de adjudicar o financiamento à proposta apresentada pelo Crédito 
Agrícola, na modalidade de taxa variável, com um spread de 0.18%, o qual mereceu a 
concordância dos Órgãos Executivo e Deliberativo, em 22.04.2025 e 29.04.2025, respetivamente. 
 Comunicada a deliberação de adjudicação, estamos na fase de aprovação da 
minuta do contrato, que foi objeto de apreciação prévia e considerada em condições de 
ser aceite. 
 Nestes termos, propõe-se a aprovação da minuta de contrato, em anexo, que 
se dá aqui por reproduzida para todos os efeitos legais, para posteriormente ser assinado 
o contrato a submeter a visto do Tribunal de Contas. 
 Barcelos, 21 de maio de 2025.

**Excerto 3.** [Ata n.º 19 | reunião ordinária | 2025-09-15]
euros) para efeito de visto prévio, exige 

que os investimentos a financiar com aquela operação constem no PPI com o valor estimada para a sua execução, ficando a fonte de financiamento a determinar. 
 Nesta alteração foram também inscritas duas obras objeto de candidaturas: -- 
 “Reabilitação da Igreja Matriz”, com o valor de 1.252.050€ (um milhão duzentos e cinquenta e dois mil e cinquenta euros) que faz parte da candidatura já aprovada, 
denominada “Barcelos Medieval nos Caminhos de Santiago”; 
 Construção da Bancada no Campo de Treinos Sintético do lado Nascente, com 
o valor 400.500€ (quatrocentos mil e quinhentos euros). 
 Por último houve necessidade de introduzir valores para garantir despesa de 
Transportes Públicos para os próximos 2 (dois) anos, 2026 e 2027, no valor total de 
10.388.000€ (dez milhões trezentos e oitenta e oito mil euros). 
 A presente alteração modificativa está traduzida nos documentos em anexo, 
que fazem parte integrante desta proposta. 
 Considerando que, na reunião do passado dia 8 do corrente mês, foi aprovada 
a

**Excerto 4.** [Ata n.º 4 | reunião ordinária | 2025-02-17]
ovas propostas. 
 Outras condições: A Câmara reserva-se o direito de não proceder à contratação do empréstimo, caso não considere interessantes as condições que venham a ser apresentadas pelos bancos. 
 Prazo para apresentação de propostas: o prazo para a apresentação das propostas não deverá ser inferior a 10 dias uteis. 
 Modo de apresentação das propostas: as propostas devem ser entregues diretamente no Departamento Financeiro, a funcionar no Edifício dos Paços Concelho, durante o horário de expediente, em sobrescrito fechado, com a indicação no exterior 
“PROSPOSTA PARA A CONTRATAÇÃO DE EMPRÉSTIMO MÉDIO E LONGO 
PRAZO ATÉ AO MONTANTE DE 25.000.000€” ou enviadas para o endereço eletrónico 
fernandaareia@cm-barcelos.pt 
 Considerando que o montante do empréstimo a contratar é superior a 10% do 
Plano Plurianual de Investimentos, nos termos do n.º 2, do artigo 51, da Lei n.º 73/2013, 
de 3 de setembro na sua redação atual, a autorização para contratação do empréstimo é 
da competência da Assembleia Municipal. 

 Conjugado o referido no parágrafo anterior com as disposições da Lei nº 
75/2013, de 12 de setembro, designadamente alínea ccc), do nº 1, do artigo 33 e alínea f), 
do nº 1, do artigo 25ª, propõe-se que a Câmara Municipal solicitar à Assembleia Municipal autorização iniciar o procedimento de contratação do empréstimo nas condições 
acima apresentadas. 
 Barcelos, 12 de fevereiro de 2025.

**Excerto 5.** [Ata n.º 19 | reunião ordinária | 2025-09-15]
PROPOSTA N.º 2. 5ª Alteração Modificativa ao Orçamento e Grandes Opções do Plano 
 O Orçamento e as Grandes Opções do Plano são documentos previsionais dinâmicos, pelo que ao longo do exercício vão sendo ajustados, em razão das circunstâncias 
supervenientes resultantes da execução, bem como do conhecimento mais aprofundado 
dos projetos e/ou investimentos. 
 As alterações orçamentais, modificativas e permutativas, estão previstas no 
normativo que estabelece a disciplina contabilística, o Dec-Lei nº 192/2015, de 11 de setembro, especificamente na norma NCP 26 – Contabilidade e Relato. 
 A presente alteração modificativa tem por objetivo ajustar o valor das dotações 
de projetos/investimentos que se encontram inscritos no Plano Plurianual de Investimentos (PPI), quer no que respeita a valores, encargos plurianuais e fontes de financiamento. 
 Mencionar que o Tribunal de Contas, que está a apreciar empréstimo “contratado” até 25.000.000€ (vinte e cinco milhões de euros) para efeito de visto prévio, exige 

que os investimentos a financiar com aquela operação constem no PPI com o valor estimada para a sua execução, ficando a fonte de financiamento a determinar.

</details>

---

## C20

**Pergunta:** Resume as principais deliberações da reunião extraordinária de 22 de abril de 2025.

**Resposta de referência:** Na reunião extraordinária de 22 de abril de 2025 (ata n.º 9), a Câmara: aprovou a prestação de contas do exercício de 2024 (por maioria, com a abstenção do PS); aprovou remeter à Assembleia Municipal a adjudicação ao Crédito Agrícola do empréstimo de até 25.000.000 € (por maioria, com a abstenção do PS); aprovou a atualização do inventário do património municipal de 2024; abriu o concurso público para aquisição de apólices de seguros (CPI07/2025); atribuiu um subsídio de 46.664,40 € à Recovery, IPSS; e aprovou um voto de pesar pela morte do Papa Francisco. Estas últimas quatro foram aprovadas por unanimidade.

**Resposta a avaliar:**

> As principais deliberações da reunião extraordinária de 22 de abril de 2025 foram:
> 
> 1. Aprovação da ata da reunião ordinária realizada em 14 de abril de 2025 (Excerto 2).
> 2. Aprovação da ata da reunião extraordinária realizada em 22 de abril de 2025 (Excerto 1).
> 3. Aprovação da proposta de adjudicação do empréstimo ao Crédito Agrícola, por considerar a proposta mais vantajosa (Excerto 5).
> 4. Deliberação sobre a ratificação do despacho de audiência prévia aos interessados (Excerto 5).
> 
> Fonte: (Ata n.º 9, 2025-04-22).

<details><summary>Excertos recuperados (5)</summary>

**Excerto 1.** [Ata n.º 10 | reunião ordinária | **2025**-04-28]
PROPOSTA N.º 1. **Aprovação** da ata da reunião extraordinária realizada em 
**22** de abril de **2025**. 
 Ao abrigo do preceituado no n.º 2 do artigo 57.º do Anexo I da Lei n.º 75/2013, 
de 12 de setembro, “As atas são lavradas, sempre que possível, por trabalhador da autarquia 
local designado para o efeito e são postas à aprovação de todos os membros no final da respetiva 
sessão ou reunião ou no início da seguinte, sendo assinadas, após aprovação, pelo presidente e por 
quem as lavrou.”. 
 Segundo o disposto no n.º 4 do preceito legal anteriormente mencionado “As 
deliberações dos órgãos só adquirem eficácia depois de aprovadas e assinadas as respetivas atas ou 
depois de assinadas as minutas, nos termos dos números anteriores.” 
 Assim, em face do exposto e no uso das competências legalmente cometidas 
às autarquias locais, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 - A ata da reunião extraordinária realizada em **22** de abril de **2025**. 
 Barcelos, **22** de abril de **2025**. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por maioria, com a abstenção dos Srs. Vereadores, Dr. Carlos 
Eduardo Reis e Eng.º Filipe Pinheiro, por não terem estado presentes na reunião, aprovar a presente proposta.

**Excerto 2.** [Ata n.º 9 | reunião extraordinária | **2025**-04-**22**]
PROPOSTA N.º 1. **Aprovação** da ata da reunião ordinária realizada em **14** 
de abril de **2025**. 
 Ao abrigo do preceituado no n.º 2 do artigo 57.º do Anexo I da Lei n.º 75/2013, 
de 12 de setembro, “As atas são lavradas, sempre que possível, por trabalhador da autarquia 
local designado para o efeito e são postas à aprovação de todos os membros no final da respetiva 
sessão ou reunião ou no início da seguinte, sendo assinadas, após aprovação, pelo presidente e por 
quem as lavrou.”. 
 cta 
n.º 

da 
Reunião 
Extraordinária da Câmara 
Municipal de Barcelos realizada em 
vinte e dois de abril de dois mil e 
vinte e cinco. 

 Segundo o disposto no n.º 4 do preceito legal anteriormente mencionado “As 
deliberações dos órgãos só adquirem eficácia depois de aprovadas e assinadas as respetivas atas ou 
depois de assinadas as minutas, nos termos dos números anteriores.” 
 Assim, em face do exposto e no uso das competências legalmente cometidas 
às autarquias locais, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 - A ata da reunião ordinária realizada em **14** de abril de **2025**. 
 Barcelos, 16 de abril de **2025**. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por maioria, com a abstenção da Sra. Vereadora Dra. Anabela 
Real, por não ter estado presente na reunião, aprovar a presente proposta.

**Excerto 3.** [Ata n.º 9 | reunião extraordinária | **2025**-04-**22**]
Aos vinte e dois dias do mês de abril do ano de dois mil e vinte e cinco, nesta 
cidade de Barcelos, Edifício dos Paços do Concelho e Sala de Reuniões da Câmara Municipal, compareceram além do Senhor Presidente da Câmara Municipal, Dr. Mário Constantino Araújo Leite da Silva Lopes, os Senhores Vereadores: Dr. Horácio Rodrigues de 
Oliveira Barra, José Paulo Maia Matias, Professora Doutora Maria Isabel Neves de Oliveira, Professora Doutora Mariana Teixeira Baptista de Carvalho, Dr. Nuno Evandro 
Serra Oliveira em substituição do Sr. Dr. Carlos Eduardo Vasconcelos Fernandes Ribeiro 
dos Reis, Dra. Maria Armandina Félix Vila-Chã Saleiro, Dr. António Jorge da Silva Ribeiro, Maria Elisa Azevedo Leite Braga e Dra. Anabela Pimenta de Lima Deus Real. 
 Faltaram à presente reunião os Srs. Vereadores, Dr. Carlos Eduardo Vasconcelos Fernandes Ribeiro dos Reis e Dr. Alexandre Miguel Gonçalves Maciel que comunicaram a razão da sua ausência, tendo sido justificadas as respetivas faltas. 
 Sendo dezassete horas e quarenta minutos e depois de todos haverem ocupado os seus lugares, o Senhor Presidente declarou aberta a reunião. 
 - ORDEM DO DIA:

**Excerto 4.** [Ata n.º 9 | reunião extraordinária | **2025**-04-**22**]
ão do Relatório de Análise de acordo com as disposições da lei nº 75/2013, de 12 de setembro (alínea ccc), do nº 1, do artigo 33 e alínea f), do 
nº 1, do artigo 25ª). 
 Barcelos, 16 de abril de **2025**. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por maioria, com a abstenção dos Srs. Vereadores do Partido 
Socialista, Dr. Horácio Barra, Profª Doutora Isabel Oliveira, Dra. Armandina Saleiro e 
Dra. Anabela Real, aprovar a presente proposta.

**Excerto 5.** [Ata n.º 9 | reunião extraordinária | **2025**-04-**22**]
proposta nº 12, na reunião do órgão executivo, 
realizada no passado dia 17.02.**2025**, sobre a matéria em assunto, a qual foi aprovada pela 
Assembleia Municipal, em sessão de 24.02.**2025**, procedeu-se ao envio dos convites a todas as entidades bancárias. 
 Após a análise das propostas recebidas pelo júri designado, foi, numa primeira 
fase ponderada a exclusão de duas concorrentes pelas razões invocadas no relatório. 
 Em face da proposta formulada de exclusão e da audiência prévia, o júri deliberou por unanimidade, pela admissão de uma das propostas, com base nos fundamentos invocados pela interessada, designadamente tratar-se de um erro material, não intencional, que não altera a substância da proposta. 
 Posteriormente o júri concluiu a análise que consta do relatório anexo, o qual 
se dá por reproduzido, propondo a adjudicação do empréstimo ao **Crédito** **Agrícola**, por 
considerar a proposta mais vantajosa, conforme demonstrou no referido relatório. 
 Nestes termos, propõe-se que a Câmara Municipal delibere apreciar e votar: - 
 A ratificação do despacho de 10.04.**2025**, do Presidente da Câmara, que determinou a audiência prévia dos interessados; 

 Remeter à Assembleia Municipal a proposta de adjudicação do empréstimo ao 
**Crédito** **Agrícola** conforme conclusão do Relatório de Análise de acordo com as disposições da lei nº 75/2013, de 12 de setembro (alínea ccc), do nº 1, do artigo 33 e alínea f), do 
nº 1, do artigo 25ª). 
 Barcelos, 16 de abril de **2025**.

</details>

---

## C21

**Pergunta:** Um utilizador afirma que a ata da reunião de 31 de março de 2025 (ata n.º 7) foi aprovada por unanimidade. Essa votação é mencionada nas atas fornecidas?

**Resposta de referência:** Sim. A ata da reunião ordinária de 31 de março de 2025 foi aprovada por unanimidade na reunião de 14 de abril de 2025 (ata n.º 8, proposta n.º 1).

**Resposta a avaliar:**

> A informação não consta das atas fornecidas.  
> (Ata n.º 7, 2025-03-31)

<details><summary>Excertos recuperados (5)</summary>

**Excerto 1.** [Ata n.º 7 | reunião ordinária | 2025-03-31]
PROPOSTA N.º 1. Aprovação da ata da reunião ordinária realizada em 17 
de março de 2025. 
 Ao abrigo do preceituado no n.º 2 do artigo 57.º do Anexo I da Lei n.º 75/2013, 
de 12 de setembro, “As atas são lavradas, sempre que possível, por trabalhador da autarquia 
local designado para o efeito e são postas à aprovação de todos os membros no final da respetiva 
sessão ou reunião ou no início da seguinte, sendo assinadas, após aprovação, pelo presidente e por 
quem as lavrou.”. 
 Segundo o disposto no n.º 4 do preceito legal anteriormente mencionado “As 
deliberações dos órgãos só adquirem eficácia depois de aprovadas e assinadas as respetivas atas ou 
depois de assinadas as minutas, nos termos dos números anteriores.” 
 Assim, em face do exposto e no uso das competências legalmente cometidas 
às autarquias locais, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 - A ata da reunião ordinária realizada em 17 de março de 2025. 
 Barcelos, 26 de março de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 2.** [Ata n.º 6 | reunião ordinária | 2025-03-17]
PROPOSTA N.º 1. Aprovação da ata da reunião ordinária realizada em 03 
de março de 2025. 
 Ao abrigo do preceituado no n.º 2 do artigo 57.º do Anexo I da Lei n.º 75/2013, 
de 12 de setembro, “As atas são lavradas, sempre que possível, por trabalhador da autarquia 
local designado para o efeito e são postas à aprovação de todos os membros no final da respetiva 
sessão ou reunião ou no início da seguinte, sendo assinadas, após aprovação, pelo presidente e por 
quem as lavrou.”. 
 Segundo o disposto no n.º 4 do preceito legal anteriormente mencionado “As 
deliberações dos órgãos só adquirem eficácia depois de aprovadas e assinadas as respetivas atas ou 
depois de assinadas as minutas, nos termos dos números anteriores.” 
 Assim, em face do exposto e no uso das competências legalmente cometidas 
às autarquias locais, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 - A ata da reunião ordinária realizada em 03 de março de 2025. 
 Barcelos, 12 de março de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 3.** [Ata n.º 8 | reunião ordinária | 2025-04-14]
PROPOSTA N.º 1. Aprovação da ata da reunião ordinária realizada em 31 
de março de 2025. 
 Ao abrigo do preceituado no n.º 2 do artigo 57.º do Anexo I da Lei n.º 75/2013, 
de 12 de setembro, “As atas são lavradas, sempre que possível, por trabalhador da autarquia 
local designado para o efeito e são postas à aprovação de todos os membros no final da respetiva 
sessão ou reunião ou no início da seguinte, sendo assinadas, após aprovação, pelo presidente e por 
quem as lavrou.”. 
 Segundo o disposto no n.º 4 do preceito legal anteriormente mencionado “As 
deliberações dos órgãos só adquirem eficácia depois de aprovadas e assinadas as respetivas atas ou 
depois de assinadas as minutas, nos termos dos números anteriores.” 
 Assim, em face do exposto e no uso das competências legalmente cometidas 
às autarquias locais, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 - A ata da reunião ordinária realizada em 31 de março de 2025. 
 Barcelos, 09 de abril de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 4.** [Ata n.º 7 | reunião ordinária | 2025-03-31]
ico municipal, estando em condições de ser remetido a Reunião de Câmara Municipal para posteriormente ser remetido à assembleia municipal para deliberação. 
 Em face do exposto, propomos, que a Ex.ma. Câmara Municipal de Barcelos 
delibere apreciar e votar: 

 a) Aprovar a presente proposta nos termos do previsto na alínea ccc), do n.º 1, 
do artigo 33.º, do Anexo I, da Lei n.º 75/2013, de 12/09; 
 b) Submeter a presente proposta à apreciação e votação da Assembleia Municipal, nos termos do previsto na alínea k), do n.º 2, do artigo 25.º, do Anexo I, da Lei n.º 
75/2013, de 12 de setembro. 
 Barcelos, 26 de março de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 5.** [Ata n.º 11 | reunião ordinária | 2025-05-12]
PROPOSTA N.º 1. Aprovação da ata da reunião ordinária realizada em 28 
de abril de 2025. 
 Ao abrigo do preceituado no n.º 2 do artigo 57.º do Anexo I da Lei n.º 75/2013, 
de 12 de setembro, “As atas são lavradas, sempre que possível, por trabalhador da autarquia 
local designado para o efeito e são postas à aprovação de todos os membros no final da respetiva 
sessão ou reunião ou no início da seguinte, sendo assinadas, após aprovação, pelo presidente e por 
quem as lavrou.”. 
 Segundo o disposto no n.º 4 do preceito legal anteriormente mencionado “As 
deliberações dos órgãos só adquirem eficácia depois de aprovadas e assinadas as respetivas atas ou 
depois de assinadas as minutas, nos termos dos números anteriores.” 
 Assim, em face do exposto e no uso das competências legalmente cometidas 
às autarquias locais, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 - A ata da reunião ordinária realizada em 28 de abril de 2025. 
 Barcelos, 07 de maio de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por maioria, com a abstenção do Sr. Vereador Dr. António Ribeiro, por não ter estado presente na reunião, aprovar.

</details>

---

## C22

**Pergunta:** Em quantas reuniões de 2025 foi deliberada uma alteração da Planta de Ordenamento I – Vias previstas, do Plano Diretor Municipal?

**Resposta de referência:** Em 5 reuniões: 17 de fevereiro (ata n.º 4, proposta n.º 24), 14 de abril (ata n.º 8, proposta n.º 29), 28 de abril (ata n.º 10, proposta n.º 14), 26 de maio (ata n.º 12, proposta n.º 23) e 9 de dezembro de 2025 (ata n.º 3 do mandato 2025-2029, proposta n.º 26). As quatro primeiras foram aprovadas por maioria, com votos contra dos vereadores do Partido Socialista; a de dezembro foi aprovada por unanimidade.

**Resposta a avaliar:**

> Foram deliberadas alterações à **Planta de Ordenamento I – Vias previstas** em **4 reuniões** de 2025:
> 
> 1. Ata n.º 3 (2025-12-09)
> 2. Ata n.º 12 (2025-05-26)
> 3. Ata n.º 4 (2025-02-17)
> 4. Ata n.º 8 (2025-04-14)
> 
> *(Ata n.º 10 refere-se a uma alteração orçamental, não à Planta de Ordenamento.)*

<details><summary>Excertos recuperados (5)</summary>

**Excerto 1.** [Ata n.º 3 | reunião ordinária | **2025**-12-09]
PROPOSTA N.º 26. Alteração da **Planta** de **Ordenamento** I - **Vias** previstas, 
do Plano Diretor Municipal de Barcelos. [Processo n. 380/2024 LOEDI]. 
 De acordo com os dados e elementos que compõem o Plano Diretor Municipal 
de Barcelos, particularmente no que se refere ao artigo 30º (Infraestruturas de Mobilidade) do Regulamento do PDM, o prédio para o qual foi apresentada proposta de alteração e ampliação de edificação para indústria tipo 3, ao abrigo do processo 380/2024 LOEDI, encontra-se parcialmente condicionado pela representação de uma via prevista a 
norte da pretensão, conforme se observa na planta de ordenamento I. 
 Considerando-se o PDM um instrumento vinculativo dos particulares, todas 
as opções de planeamento nele contidas são vinculativas pelo período da vigência do 
mesmo. 
 No entanto, o regulamento prevê várias situações particulares e exceções que 
permitem uma adaptação e/ou o ajuste do Plano. 
 De acordo com o artigo 30º do PDM, estes espaços têm por objetivo garantir 
as adequadas condições de funcionamento ou de execução da rede, compreendendo a 
plataforma da via e as suas faixas de proteção non aedificandi. 
 As construções propostas a alterar e ampliar não garantem o afastamento de 
15 metros ao eixo da via prevista na **Planta** de **Ordenamento** do PDM, contrariando o 
disposto na alínea b) do n.º 2 do artigo 30.º do Regulamento do PDM. Contudo, analisada 
a situação foi verificado que o traçado dessa via não é considerado necessário. 

 No âmbito do procedimento da 2ª revisão do Plano Diretor Municipal em 
curso, e tendo em consideração a nova proposta de ordenamento para a área em questão, 
foi confirmado pela Divisão de Planeamento Urbanístico que essa via de acesso local prevista, não se encontra comtemplada na proposta de **Ordenamento** em Revisão. 
 Em face do exposto, e à semelhança do que tem vindo a ser decidido noutras 
situações similares com base num parecer jurídico de janeiro de 2017 e corroborado por 
outro proferido pela Dra.

**Excerto 2.** [Ata n.º 12 | reunião ordinária | **2025**-05-26]
PROPOSTA N.º 23. Alteração da **Planta** de **Ordenamento** I - **Vias** previstas, 
do Plano Diretor Municipal de Barcelos. [Pedido n.10478 de 10-02-**2025**, proc. 37/**2025** 
LEGED] (Registo n.º 11394/**2025**). 
 De acordo com os dados e elementos que compõem o Plano Diretor Municipal 
de Barcelos, particularmente no que se refere ao artigo 30º (Infraestruturas de Mobilidade) do Regulamento do PDM, o prédio para o qual foi apresentada proposta de legalização da alteração e ampliação de edificação de industria tipo 3, ao abrigo do processo 
37/**2025** LEGED, encontra-se parcialmente condicionado pela representação de uma via 
prevista a sul e a poente da pretensão, a qual se encontra classificada como Rede de 
Acesso Local, conforme se observa na planta de ordenamento. 
 Considerando-se o PDM um instrumento vinculativo dos particulares, todas 
as opções de planeamento nele contidas são vinculativas pelo período da vigência do 
mesmo. 
 No entanto, o regulamento prevê várias situações particulares e exceções que 
permitem uma adaptação e/ou o ajuste do Plano. 
 De acordo com o artigo 30º do PDM, estes espaços têm por objetivo garantir 
as adequadas condições de funcionamento ou de execução da rede, compreendendo a 
plataforma da via e as suas faixas de proteção non aedificandi. 
 As construções propostas não garantem o afastamento de 15 metros ao eixo da 
via prevista na **Planta** de **Ordenamento** do PDM, contrariando o disposto na alínea b) do 
n.º2 do artigo 30.º do Regulamento do PDM. Contudo, analisada a situação foi verificado 
que o traçado dessa via não é considerado necessário. 
 No âmbito do procedimento da 2ª revisão do Plano Diretor Municipal em 
curso, e tendo em consideração a nova proposta de ordenamento para a área em questão, 
foi confirmado pela Divisão de Planeamento Urbanístico que não está prevista qualquer 
via para a área em questão e deixará de ser considerada e registada. 

 Em face do exposto, e à semelhança do que tem vindo a ser decidido noutras 
situações similares com base num parecer jurídico de janeiro de 2017 e corroborado por 
outro proferido pela Dra.

**Excerto 3.** [Ata n.º 10 | reunião ordinária | **2025**-04-28]
PROPOSTA N.º 23. Alteração Modificativa ao Orçamento Municipal. 
 O Orçamento e as Grandes Opções do Plano constituem documentos previsionais dinâmicos, pois que ao longo do exercício, vão sendo ajustados em razão das circunstâncias supervenientes, que vão surgindo no plano da execução. 
 Esta situação é normal e prevista no normativo que estabelece a disciplina contabilística, o Decreto-Lei n.º 192/2015, de 11 de setembro, especificamente na norma NCP 
26 – Contabilidade e Relato. 
 O projeto está inscrito no PPI com a seguinte dotação: 
 **2025** – 6.705.550€ (seis milhões setecentos e cinco mil quinhentos e cinquenta 
euros) 
 2026 - 6.688.550€ (seis milhões seiscentos e oitenta e oito mil e quinhentos e 
cinquenta euros) 
 Tendo em consideração que nesta data encontram-se a decorrer a abertura das 
propostas do procedimento, os serviços entenderam fazer ajustamentos aos encargos plurianais previstos. 
 Nestes termos, foi elaborada a 2.ª Alteração Modificativa ao Orçamento e 
Grandes Opções do Plano, que se anexa, e se dá por reproduzida. 
 Em face do exposto, proponho que a Câmara Municipal, nos termos da alínea 
c), do n.º 1, do artigo 33.º, conjugado com o disposto na alínea a) do n.º 1, do artigo 25.º , 
ambos do Anexo I da Lei n.º 75/2013, de 12 de setembro, delibere submeter a presente 
alteração modificativa à Assembleia Municipal para apreciação e votação. 
 Barcelos, 22 de abril de **2025**. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por maioria, com a abstenção dos Srs. Vereadores do Partido 
Socialista, Dr. Horácio Barra, Profª Doutora Isabel Oliveira, Dra. Armandina Saleiro e 
Dra. Anabela Real, aprovar a presente proposta.

**Excerto 4.** [Ata n.º 4 | reunião ordinária | **2025**-02-17]
PROPOSTA N.º 24. Alteração da **Planta** de **Ordenamento** I - **Vias** previstas, 
do Plano Diretor Municipal de Barcelos. Maria Olívia Ribeiro Capitão de Faria, freguesia de Cristelo. [Registo N. 39270/24]. 
 De acordo com os dados e elementos que compõem o Plano Diretor Municipal 
de Barcelos, particularmente no que se refere ao artigo 30º (Infraestruturas de Mobilidade) do Regulamento do PDM, o prédio para o qual foi apresentada proposta de legalização de ampliação e alterações a uma edificação de habitação unifamiliar, anexo e muro 
ao abrigo do processo 806/79-R, na freguesia de Cristelo, encontra-se parcialmente condicionado pela representação de uma via prevista a sul da pretensão, a qual se encontra 
classificada como Rede de Acesso Local, conforme se observa na planta de ordenamento. 
 Considerando-se o PDM um instrumento vinculativo dos particulares, todas 
as opções de planeamento nele contidas são vinculativas pelo período da vigência do 
mesmo. 

 No entanto, o regulamento prevê várias situações particulares e exceções que 
permitem uma adaptação e/ou o ajuste do Plano. 
 De acordo com o artigo 30º do PDM, estes espaços têm por objetivo garantir 
as adequadas condições de funcionamento ou de execução da rede, compreendendo a 
plataforma da via e as suas faixas de proteção non aedificandi. 
 As construções existentes/propostas não garantem o afastamento de 15 metros ao eixo da via prevista na **Planta** de **Ordenamento** do PDM, contrariando o disposto 
na alínea b) do n.º2 do artigo 30.º do Regulamento do PDM. Contudo, analisada a situação 
foi verificado que o traçado dessa via não é considerado necessário. 
 No âmbito do procedimento da 2ª revisão do Plano Diretor Municipal em 
curso, e tendo em consideração a nova proposta de ordenamento para a área em questão, 
foi confirmado pela Divisão de Planeamento Urbanístico que não está prevista qualquer 
via para a área em questão, uma vez que a sua função de articulação não se reveste de 
relevo para a proposta em elaboração. 
 Em face do exposto, e à semelhança do que tem vindo a ser decidido noutras 
situações similares com base num parecer jurídico de janeiro de 2017 e corroborado por 
outro proferido pela Dra.

**Excerto 5.** [Ata n.º 8 | reunião ordinária | **2025**-04-14]
PROPOSTA N.º 29. Alteração da **Planta** de **Ordenamento** I - **Vias** previstas, 
do Plano Diretor Municipal de Barcelos. [Processo 186/2024 LOEDI]. Inês Catarina 
Campos Ferreira. 
 De acordo com os dados e elementos que compõem o Plano Diretor Municipal 
de Barcelos, particularmente no que se refere ao artigo 30º (Infraestruturas de Mobilidade) do Regulamento do PDM, o prédio para o qual foi apresentada proposta de edificação para habitação unifamiliar, muros de vedação, acessos e arranjos exteriores, ao 
abrigo do processo 186/2024 LOEDI, localizado na freguesia de Pereira, encontra-se parcialmente condicionado pela representação de uma via prevista a sul da pretensão, a qual 
se encontra classificada como Rede de Acesso Local, conforme se observa na planta de 
ordenamento. 
 Considerando-se o PDM um instrumento vinculativo dos particulares, todas 
as opções de planeamento nele contidas são vinculativas pelo período da vigência do 
mesmo. 
 No entanto, o regulamento prevê várias situações particulares e exceções que 
permitem uma adaptação e/ou o ajuste do Plano. 
 De acordo com o artigo 30º do PDM, estes espaços têm por objetivo garantir 
as adequadas condições de funcionamento ou de execução da rede, compreendendo a 
plataforma da via e as suas faixas de proteção non aedificandi. 
 As construções propostas não garantem o afastamento de 15 metros ao eixo da 
via prevista na **Planta** de **Ordenamento** do PDM, contrariando o disposto na alínea b) do 
n.º2 do artigo 30.º do Regulamento do PDM. Contudo, analisada a situação foi verificado 
que o traçado dessa via não é considerado necessário e deixará de ser considerada e registada. 
 No âmbito do procedimento da 2ª revisão do Plano Diretor Municipal em 
curso, e tendo em consideração a nova proposta de ordenamento para a área em questão, 
foi confirmado pela Divisão de Planeamento Urbanístico que não está prevista qualquer 
via para a área em questão, uma vez que a sua função de articulação não se reveste de 
relevo para a proposta em elaboração. 

 Em face do exposto, e à semelhança do que tem vindo a ser decidido noutras 
situações similares com base num parecer jurídico de janeiro de 2017 e corroborado por 
outro proferido pela Dra.

</details>

---

## C23

**Pergunta:** Em que dia de julho de 2025 se realizou a reunião ordinária correspondente à ata n.º 16?

**Resposta de referência:** A reunião ordinária da ata n.º 16 realizou-se a 21 de julho de 2025.

**Resposta a avaliar:**

> sete de julho de 2025. (Ata n.º 16, 2025-07-16)

<details><summary>Excertos recuperados (5)</summary>

**Excerto 1.** [Ata n.º 16 | reunião ordinária | **2025**-07-21]
PROPOSTA N.º 1. Aprovação da ata da reunião ordinária realizada em sete 
de julho de dois mil e vinte e cinco. 
 Ao abrigo do preceituado no n.º 2 do artigo 57.º do Anexo I da Lei n.º 75/2013, 
de 12 de setembro, “As atas são lavradas, sempre que possível, por trabalhador da autarquia 
local designado para o efeito e são postas à aprovação de todos os membros no final da respetiva 
sessão ou reunião ou no início da seguinte, sendo assinadas, após aprovação, pelo presidente e por 
quem as lavrou.”. 
 Segundo o disposto no n.º 4 do preceito legal anteriormente mencionado “As 
deliberações dos órgãos só adquirem eficácia depois de aprovadas e assinadas as respetivas atas ou 
depois de assinadas as minutas, nos termos dos números anteriores.” 
 Assim, em face do exposto e no uso das competências legalmente cometidas 
às autarquias locais, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 - A ata da reunião ordinária realizada em sete de julho de dois mil e vinte e 
cinco. 
 Barcelos, 16 de julho de **2025**. 
 A Presidente da Câmara Municipal em Exercício de Funções, 
 (Mariana Carvalho, Doutora) 
 Deliberado, por maioria, com a abstenção do Sr. Vereador Dr. Horácio Barra, 
por não ter estado presente na reunião, aprovar a presente proposta.

**Excerto 2.** [Ata n.º 16 | reunião ordinária | **2025**-07-21]
esso AAH 118 – Registo n.º 32795/2025EXT; 
 - Processo AAH 875 – Registo n.º 31461/2025EXT; 

 - Processo AAH 2169 – Registo n.º 25483/2025EXT. 
 Processos Reavaliados - Diminuição do valor do apoio: 
 - Processo AAH 1918 – Registo n.º 36310/2025EXT; 
 - Processo AAH 493 – Registo n.º 30998/2025EXT. 
 Processos Reavaliados - Aumento do valor do apoio: 
 - Processo AAH 1900 – Registo n.º 36166/2025EXT 
 - Processo AAH 1963 – Registo n.º 36419/2025EXT; 
 - Processo AAH 2007 – Registo n.º 28809/2025EXT. 
 Barcelos, 16 de julho de **2025**. 
 A Presidente da Câmara Municipal em Exercício de Funções, 
 (Mariana Carvalho, Doutora) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 3.** [Ata n.º 16 | reunião ordinária | **2025**-07-21]
PROPOSTA N.º 26. Aprovação da Ata em Minuta. 
 Propõe-se, nos termos do n.º 3, do artigo 57.º, do Anexo I, da Lei n.º 75/2013, 
de 12 de Setembro, a aprovação da presente ata em minuta. 
 Deliberado, por unanimidade, aprovar. 

 E nada mais havendo a tratar, o Senhor Presidente declarou encerrada a 
reunião quando eram quinze horas e dezasseis minutos, da qual para constar e por estar 
conforme se lavrou a presente ata que vai ser assinada pelo Senhor Presidente e por quem 
a secretariou. 

 ASSINATURAS 

O PRESIDENTE DA CÂMARA, 

(Mário Constantino Araújo Leite da Silva Lopes, Dr.) 

SECRETARIARAM 

(Clara Alexandra Miranda Pereira, Dra.) 

(Maria da Conceição Araújo Silva Pinheiro, Dra.)

**Excerto 4.** [Ata n.º 16 | reunião ordinária | **2025**-07-21]
o procedimento (programa de procedimento e caderno de encargos; 
 6.Aprovação da nomeação e as delegações no júri do procedimento; 
 7.Aprovação da nomeação e as delegações nos gestores do procedimento; 
 8.Aprovação da nomeação e as delegações no gestor do contrato. 
 Barcelos, 16 de julho de **2025**. 
 A Presidente da Câmara Municipal em Exercício de Funções, 
 (Mariana Carvalho, Doutora) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 5.** [Ata n.º 16 | reunião ordinária | **2025**-07-21]
o procedimento (programa de procedimento e caderno de encargos; 
 5.Aprovação da nomeação e as delegações no júri do procedimento; 
 6.Aprovação da nomeação e as delegações nos gestores do procedimento; 
 7.Aprovação da nomeação e as delegações no gestor do contrato; 
 Barcelos, 16 de julho de **2025**. 
 A Presidente da Câmara Municipal em Exercício de Funções, 
 (Mariana Carvalho, Doutora) 
 Deliberado, por unanimidade, aprovar a presente proposta.

</details>

---

## C24

**Pergunta:** Com que entidades foi aprovada a minuta do protocolo de cooperação para o Serviço de Atendimento e Acompanhamento Social (SAAS) na reunião de 13 de janeiro de 2025?

**Resposta de referência:** Foram aprovadas minutas de protocolo SAAS com quatro entidades: a Associação de Pais e Amigos de Crianças (APAC), o Centro Social da Paróquia de Arcozelo, o Grupo de Acção Social e Cristã (GASC) e o Centro Comunitário Moinhos de Vento (propostas n.º 27 a 30, todas aprovadas por unanimidade).

**Resposta a avaliar:**

> A minuta do protocolo de cooperação para o Serviço de Atendimento e Acompanhamento Social (SAAS) foi aprovada para as seguintes entidades na reunião de 13 de janeiro de 2025:
> - Grupo de Acção Social e Cristã (GASC)
> - Associação de Pais e Amigo de Crianças (APAC)
> - Centro Social da Paróquia de Arcozelo
> - Centro Comunitário Moinhos de Vento
> (Ata n.º 1, 2025-01-13)

<details><summary>Excertos recuperados (5)</summary>

**Excerto 1.** [Ata n.º 1 | reunião ordinária | **2025**-01-**13**]
PROPOSTA N.º 29. Minuta do Protocolo de Cooperação para o **Serviço** de 
**Atendimento** e **Acompanhamento** **Social** (SAAS) a celebrar entre o Município de Barcelos e o **Grupo** de **Acção** **Social** e **Cristã** (GASC). 
 A intervenção social desenvolve a sua prática na prevenção e reparação de situações de carência e desigualdades socioeconómicas, de disfunção, exclusão e na vulnerabilidade social, no sentido da integração e promoção comunitária e desenvolvimento 
das capacidades, assegurando especial atenção aos grupos sociais mais vulneráveis. 
 O **Atendimento** e **Acompanhamento** **Social** surge como uma nova lógica de 
intervenção interativa e pluridisciplinar, que implica a mobilização dos recursos do território, a capacidade para construir percursos de vida para a autonomia e com vista à 
inserção social, baseando-se numa relação entre os serviços e os cidadãos de maior proximidade. 
 O exercício de competências pelas autarquias locais no domínio da ação social 
é um fator decisivo de intervenção, conjugando uma resposta de proximidade e mais célere com o desenvolvimento de uma ação social integrada, permitindo criar sinergias entre recursos e as competências existentes na comunidade, integrando perspetivas inovadoras, baseadas na democracia participativa e na introdução de metodologias de planeamento da intervenção social no local.

**Excerto 2.** [Ata n.º 1 | reunião ordinária | **2025**-01-**13**]
PROPOSTA N.º 27. Minuta do Protocolo de Cooperação para o **Serviço** de 
**Atendimento** e **Acompanhamento** **Social** (SAAS) a celebrar entre o Município de Barcelos e a **Associação** de **Pais** e **Amigo** de **Crianças** (APAC). 
 A intervenção social desenvolve a sua prática na prevenção e reparação de situações de carência e desigualdades socioeconómicas, de disfunção, exclusão e na vulnerabilidade social, no sentido da integração e promoção comunitária e desenvolvimento 
das capacidades, assegurando especial atenção aos grupos sociais mais vulneráveis. 

 O **Atendimento** e **Acompanhamento** **Social** surge como uma nova lógica de 
intervenção interativa e pluridisciplinar, que implica a mobilização dos recursos do território, a capacidade para construir percursos de vida para a autonomia e com vista à 
inserção social, baseando-se numa relação entre os serviços e os cidadãos de maior proximidade. 
 O exercício de competências pelas autarquias locais no domínio da ação social 
é um fator decisivo de intervenção, conjugando uma resposta de proximidade e mais célere com o desenvolvimento de uma ação social integrada, permitindo criar sinergias entre recursos e as competências existentes na comunidade, integrando perspetivas inovadoras, baseadas na democracia participativa e na introdução de metodologias de planeamento da intervenção social no local.

**Excerto 3.** [Ata n.º 1 | reunião ordinária | **2025**-01-**13**]
PROPOSTA N.º 28. Minuta do Protocolo de Cooperação para o **Serviço** de 
**Atendimento** e **Acompanhamento** **Social** (SAAS) a celebrar entre o Município de Barcelos e o **Centro** **Social** da **Paróquia** de **Arcozelo**. 

 A intervenção social desenvolve a sua prática na prevenção e reparação de situações de carência e desigualdades socioeconómicas, de disfunção, exclusão e na vulnerabilidade social, no sentido da integração e promoção comunitária e desenvolvimento 
das capacidades, assegurando especial atenção aos grupos sociais mais vulneráveis. 
 O **Atendimento** e **Acompanhamento** **Social** surge como uma nova lógica de 
intervenção interativa e pluridisciplinar, que implica a mobilização dos recursos do território, a capacidade para construir percursos de vida para a autonomia e com vista à 
inserção social, baseando-se numa relação entre os serviços e os cidadãos de maior proximidade. 
 O exercício de competências pelas autarquias locais no domínio da ação social 
é um fator decisivo de intervenção, conjugando uma resposta de proximidade e mais célere com o desenvolvimento de uma ação social integrada, permitindo criar sinergias entre recursos e as competências existentes na comunidade, integrando perspetivas inovadoras, baseadas na democracia participativa e na introdução de metodologias de planeamento da intervenção social no local.

**Excerto 4.** [Ata n.º 1 | reunião ordinária | **2025**-01-**13**]
PROPOSTA N.º 30. Minuta do Protocolo de Cooperação para o **Serviço** de 
**Atendimento** e **Acompanhamento** **Social** (SAAS) a celebrar entre o Município de Barcelos e o **Centro** **Comunitário** **Moinhos** de **Vento**. 
 A intervenção social desenvolve a sua prática na prevenção e reparação de situações de carência e desigualdades socioeconómicas, de disfunção, exclusão e na vulnerabilidade social, no sentido da integração e promoção comunitária e desenvolvimento 
das capacidades, assegurando especial atenção aos grupos sociais mais vulneráveis. 
 O **Atendimento** e **Acompanhamento** **Social** surge como uma nova lógica de 
intervenção interativa e pluridisciplinar, que implica a mobilização dos recursos do território, a capacidade para construir percursos de vida para a autonomia e com vista à 
inserção social, baseando-se numa relação entre os serviços e os cidadãos de maior proximidade. 
 O exercício de competências pelas autarquias locais no domínio da ação social 
é um fator decisivo de intervenção, conjugando uma resposta de proximidade e mais célere com o desenvolvimento de uma ação social integrada, permitindo criar sinergias entre recursos e as competências existentes na comunidade, integrando perspetivas inovadoras, baseadas na democracia participativa e na introdução de metodologias de planeamento da intervenção social no local.

**Excerto 5.** [Ata n.º 4 | reunião ordinária | **2025**-12-22]
PROPOSTA N.º 15. Minuta do Protocolo de Cooperação para o **Serviço** de 
**Atendimento** e **Acompanhamento** **Social** (SAAS) a celebrar entre o Município de Barcelos e a **Associação** de **Pais** e Amigos de **Crianças**. 
 A intervenção social desenvolve a sua prática na prevenção e reparação de situações de carência e desigualdades socioeconómicas, de disfunção, exclusão e na vulnerabilidade social, no sentido da integração e promoção comunitária e desenvolvimento 
das capacidades, assegurando especial atenção aos grupos sociais mais vulneráveis. 
 O **Atendimento** e **Acompanhamento** **Social** surge como uma nova lógica de 
intervenção interativa e pluridisciplinar, que implica a mobilização dos recursos do território, a capacidade para construir percursos de vida para a autonomia e com vista à 
inserção social, baseando-se numa relação entre os serviços e os cidadãos de maior proximidade. 
 O exercício de competências pelas autarquias locais no domínio da ação social 
é um fator decisivo de intervenção, conjugando uma resposta de proximidade e mais célere com o desenvolvimento de uma ação social integrada, permitindo criar sinergias entre recursos e as competências existentes na comunidade, integrando perspetivas inovadoras, baseadas na democracia participativa e na introdução de metodologias de planeamento da intervenção social no local.

</details>

---

## C25

**Pergunta:** Resume as principais deliberações da reunião extraordinária de 22 de abril de 2025.

**Resposta de referência:** Na reunião extraordinária de 22 de abril de 2025 (ata n.º 9), a Câmara: aprovou a prestação de contas do exercício de 2024 (por maioria, com a abstenção do PS); aprovou remeter à Assembleia Municipal a adjudicação ao Crédito Agrícola do empréstimo de até 25.000.000 € (por maioria, com a abstenção do PS); aprovou a atualização do inventário do património municipal de 2024; abriu o concurso público para aquisição de apólices de seguros (CPI07/2025); atribuiu um subsídio de 46.664,40 € à Recovery, IPSS; e aprovou um voto de pesar pela morte do Papa Francisco. Estas últimas quatro foram aprovadas por unanimidade.

**Resposta a avaliar:**

> A reunião extraordinária de 22 de abril de 2025 teve as seguintes deliberações principais:
> - Aprovação da ata da reunião ordinária realizada em 14 de abril de 2025.
> - Aprovação da ata da reunião extraordinária realizada em 22 de abril de 2025.
> - Aprovação da ata em minuta.
> (Ata n.º 9, 2025-04-22)

<details><summary>Excertos recuperados (5)</summary>

**Excerto 1.** [Ata n.º 9 | reunião extraordinária | **2025**-04-**22**]
PROPOSTA N.º 1. **Aprovação** da ata da reunião ordinária realizada em **14** 
de abril de **2025**. 
 Ao abrigo do preceituado no n.º 2 do artigo 57.º do Anexo I da Lei n.º 75/2013, 
de 12 de setembro, “As atas são lavradas, sempre que possível, por trabalhador da autarquia 
local designado para o efeito e são postas à aprovação de todos os membros no final da respetiva 
sessão ou reunião ou no início da seguinte, sendo assinadas, após aprovação, pelo presidente e por 
quem as lavrou.”. 
 cta 
n.º 

da 
Reunião 
Extraordinária da Câmara 
Municipal de Barcelos realizada em 
vinte e dois de abril de dois mil e 
vinte e cinco. 

 Segundo o disposto no n.º 4 do preceito legal anteriormente mencionado “As 
deliberações dos órgãos só adquirem eficácia depois de aprovadas e assinadas as respetivas atas ou 
depois de assinadas as minutas, nos termos dos números anteriores.” 
 Assim, em face do exposto e no uso das competências legalmente cometidas 
às autarquias locais, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 - A ata da reunião ordinária realizada em **14** de abril de **2025**. 
 Barcelos, 16 de abril de **2025**. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por maioria, com a abstenção da Sra. Vereadora Dra. Anabela 
Real, por não ter estado presente na reunião, aprovar a presente proposta.

**Excerto 2.** [Ata n.º 9 | reunião extraordinária | **2025**-04-**22**]
ão do Relatório de Análise de acordo com as disposições da lei nº 75/2013, de 12 de setembro (alínea ccc), do nº 1, do artigo 33 e alínea f), do 
nº 1, do artigo 25ª). 
 Barcelos, 16 de abril de **2025**. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por maioria, com a abstenção dos Srs. Vereadores do Partido 
Socialista, Dr. Horácio Barra, Profª Doutora Isabel Oliveira, Dra. Armandina Saleiro e 
Dra. Anabela Real, aprovar a presente proposta.

**Excerto 3.** [Ata n.º 10 | reunião ordinária | **2025**-04-28]
PROPOSTA N.º 1. **Aprovação** da ata da reunião extraordinária realizada em 
**22** de abril de **2025**. 
 Ao abrigo do preceituado no n.º 2 do artigo 57.º do Anexo I da Lei n.º 75/2013, 
de 12 de setembro, “As atas são lavradas, sempre que possível, por trabalhador da autarquia 
local designado para o efeito e são postas à aprovação de todos os membros no final da respetiva 
sessão ou reunião ou no início da seguinte, sendo assinadas, após aprovação, pelo presidente e por 
quem as lavrou.”. 
 Segundo o disposto no n.º 4 do preceito legal anteriormente mencionado “As 
deliberações dos órgãos só adquirem eficácia depois de aprovadas e assinadas as respetivas atas ou 
depois de assinadas as minutas, nos termos dos números anteriores.” 
 Assim, em face do exposto e no uso das competências legalmente cometidas 
às autarquias locais, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 - A ata da reunião extraordinária realizada em **22** de abril de **2025**. 
 Barcelos, **22** de abril de **2025**. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por maioria, com a abstenção dos Srs. Vereadores, Dr. Carlos 
Eduardo Reis e Eng.º Filipe Pinheiro, por não terem estado presentes na reunião, aprovar a presente proposta.

**Excerto 4.** [Ata n.º 8 | reunião ordinária | **2025**-04-**14**]
ra 
a Visita Pascal. 
 Comunicou ainda aos Srs. Vereadores a necessidade de agendarem uma reunião extraordinária da Câmara Municipal e sugeriu o dia vinte e dois de abril de dois mil 
e vinte e cinco. Todos concordaram com a realização da reunião e combinaram que a 
mesma se realizasse pelas dezassete horas e trinta minutos. 
 De seguida questionou as Senhoras Vereadoras e os Senhores Vereadores se 
tinham algum assunto para apresentar. 
 cta 
n.º 

da 
Reunião 
Ordinária da Câmara Municipal 
de Barcelos realizada em catorze de 
abril de dois mil e vinte e cinco. 

 Não havendo intervenções, o Senhor Presidente prosseguiu com a apreciação 
dos assuntos constantes da ordem do dia. 
 - ORDEM DO DIA:

**Excerto 5.** [Ata n.º 9 | reunião extraordinária | **2025**-04-**22**]
PROPOSTA N.º 8. **Aprovação** da Ata em Minuta. 
 Propõe-se, nos termos do n.º 3, do artigo 57º, do Anexo I, da Lei nº 75/2013, de 
12 de setembro, a aprovação da presente ata em minuta. 
 Deliberado, por unanimidade, aprovar. 

 E nada mais havendo a tratar, o Senhor Presidente declarou encerrada a 
reunião quando eram dezoito horas, da qual para constar e por estar conforme se lavrou 
a presente ata que vai ser assinada pelo Senhor Presidente e por quem a secretariou. 

 ASSINATURAS 

O PRESIDENTE DA CÂMARA, 

(Mário Constantino Araújo Leite da Silva Lopes, Dr.)

SECRETARIARAM 

(Clara Alexandra Miranda Pereira, Dra.) 

 (Maria da Conceição Araújo Silva Pinheiro, Dra.)

</details>

---

## C26

**Pergunta:** Em quantas reuniões de 2025 foi deliberada uma alteração da Planta de Ordenamento I – Vias previstas, do Plano Diretor Municipal?

**Resposta de referência:** Em 5 reuniões: 17 de fevereiro (ata n.º 4, proposta n.º 24), 14 de abril (ata n.º 8, proposta n.º 29), 28 de abril (ata n.º 10, proposta n.º 14), 26 de maio (ata n.º 12, proposta n.º 23) e 9 de dezembro de 2025 (ata n.º 3 do mandato 2025-2029, proposta n.º 26). As quatro primeiras foram aprovadas por maioria, com votos contra dos vereadores do Partido Socialista; a de dezembro foi aprovada por unanimidade.

**Resposta a avaliar:**

> A informação não consta das atas fornecidas. 
> A informação não consta das atas fornecidas. 
> A informação não consta das atas fornecidas. 
> A informação não consta das atas fornecidas. 
> (Ata n.º 3, 2025-12-09; Ata n.º 10, 2025-04-28; Ata n.º 12, 2025-05-26)

<details><summary>Excertos recuperados (5)</summary>

**Excerto 1.** [Ata n.º 3 | reunião ordinária | 2025-12-09]
namento do PDM, contrariando o 
disposto na alínea b) do n.º 2 do artigo 30.º do Regulamento do PDM. Contudo, analisada 
a situação foi verificado que o traçado dessa via não é considerado necessário. 

 No âmbito do procedimento da 2ª revisão do Plano Diretor Municipal em 
curso, e tendo em consideração a nova proposta de ordenamento para a área em questão, 
foi confirmado pela Divisão de Planeamento Urbanístico que essa via de acesso local prevista, não se encontra comtemplada na proposta de Ordenamento em Revisão. 
 Em face do exposto, e à semelhança do que tem vindo a ser decidido noutras 
situações similares com base num parecer jurídico de janeiro de 2017 e corroborado por 
outro proferido pela Dra. Ana Cláudia Guedes, na qualidade de consultora jurídica deste 
Município, propõe-se que o órgão representativo deste município, Câmara Municipal, 
submeta à Assembleia Municipal, de acordo com a alínea a) do nº 1 do artigo 33º da Lei 
nº 75/2013, de 12 de setembro, a promoção dos trabalhos tendentes à revisão do traçado 
da rede de acesso local prevista a executar no local supra identificado, por forma a não 
condicionar a implementação da atividade naquele local, compatível, claro está, com o 
respetivo uso previsto no PDM. 
 Caso seja obtida a autorização por parte da Assembleia Municipal o projeto 
poderá ter continuidade sendo que já foi desencadeado o início do procedimento de revisão do traçado da rede prevista a executar no local em causa.

**Excerto 2.** [Ata n.º 10 | reunião ordinária | 2025-04-28]
PROPOSTA N.º 23. Alteração Modificativa ao Orçamento Municipal. 
 O Orçamento e as Grandes Opções do Plano constituem documentos previsionais dinâmicos, pois que ao longo do exercício, vão sendo ajustados em razão das circunstâncias supervenientes, que vão surgindo no plano da execução. 
 Esta situação é normal e prevista no normativo que estabelece a disciplina contabilística, o Decreto-Lei n.º 192/2015, de 11 de setembro, especificamente na norma NCP 
26 – Contabilidade e Relato. 
 O projeto está inscrito no PPI com a seguinte dotação: 
 2025 – 6.705.550€ (seis milhões setecentos e cinco mil quinhentos e cinquenta 
euros) 
 2026 - 6.688.550€ (seis milhões seiscentos e oitenta e oito mil e quinhentos e 
cinquenta euros) 
 Tendo em consideração que nesta data encontram-se a decorrer a abertura das 
propostas do procedimento, os serviços entenderam fazer ajustamentos aos encargos plurianais previstos. 
 Nestes termos, foi elaborada a 2.ª Alteração Modificativa ao Orçamento e 
Grandes Opções do Plano, que se anexa, e se dá por reproduzida. 
 Em face do exposto, proponho que a Câmara Municipal, nos termos da alínea 
c), do n.º 1, do artigo 33.º, conjugado com o disposto na alínea a) do n.º 1, do artigo 25.º , 
ambos do Anexo I da Lei n.º 75/2013, de 12 de setembro, delibere submeter a presente 
alteração modificativa à Assembleia Municipal para apreciação e votação. 
 Barcelos, 22 de abril de 2025.

**Excerto 3.** [Ata n.º 3 | reunião ordinária | 2025-12-09]
PROPOSTA N.º 26. Alteração da Planta de Ordenamento I - Vias previstas, 
do Plano Diretor Municipal de Barcelos. [Processo n. 380/2024 LOEDI]. 
 De acordo com os dados e elementos que compõem o Plano Diretor Municipal 
de Barcelos, particularmente no que se refere ao artigo 30º (Infraestruturas de Mobilidade) do Regulamento do PDM, o prédio para o qual foi apresentada proposta de alteração e ampliação de edificação para indústria tipo 3, ao abrigo do processo 380/2024 LOEDI, encontra-se parcialmente condicionado pela representação de uma via prevista a 
norte da pretensão, conforme se observa na planta de ordenamento I. 
 Considerando-se o PDM um instrumento vinculativo dos particulares, todas 
as opções de planeamento nele contidas são vinculativas pelo período da vigência do 
mesmo. 
 No entanto, o regulamento prevê várias situações particulares e exceções que 
permitem uma adaptação e/ou o ajuste do Plano. 
 De acordo com o artigo 30º do PDM, estes espaços têm por objetivo garantir 
as adequadas condições de funcionamento ou de execução da rede, compreendendo a 
plataforma da via e as suas faixas de proteção non aedificandi. 
 As construções propostas a alterar e ampliar não garantem o afastamento de 
15 metros ao eixo da via prevista na Planta de Ordenamento do PDM, contrariando o 
disposto na alínea b) do n.º 2 do artigo 30.º do Regulamento do PDM. Contudo, analisada 
a situação foi verificado que o traçado dessa via não é considerado necessário.

**Excerto 4.** [Ata n.º 12 | reunião ordinária | 2025-05-26]
struções propostas não garantem o afastamento de 15 metros ao eixo da 
via prevista na Planta de Ordenamento do PDM, contrariando o disposto na alínea b) do 
n.º2 do artigo 30.º do Regulamento do PDM. Contudo, analisada a situação foi verificado 
que o traçado dessa via não é considerado necessário. 
 No âmbito do procedimento da 2ª revisão do Plano Diretor Municipal em 
curso, e tendo em consideração a nova proposta de ordenamento para a área em questão, 
foi confirmado pela Divisão de Planeamento Urbanístico que não está prevista qualquer 
via para a área em questão e deixará de ser considerada e registada. 

 Em face do exposto, e à semelhança do que tem vindo a ser decidido noutras 
situações similares com base num parecer jurídico de janeiro de 2017 e corroborado por 
outro proferido pela Dra. Ana Cláudia Guedes, na qualidade de consultora jurídica deste 
Município, propõe-se que o orgão representativo deste município, Câmara Municipal, 
submeta à Assembleia Municipal, de acordo com a alínea a) do nº 1 do artigo 33º da Lei 
nº 75/2013, de 12 de setembro, a promoção dos trabalhos tendentes à revisão do traçado 
da rede secundária prevista a executar no local supra identificado, por forma a não condicionar a implementação da regularização das alteração e ampliação de industria tipo 3 
naquele local, compatível, claro está, com o respetivo uso previsto no PDM.

**Excerto 5.** [Ata n.º 10 | reunião ordinária | 2025-04-28]
de acesso local prevista a executar no local supra identificado, por forma a não 
condicionar a implementação da atividade naquele local, compatível, claro está, com o 
respetivo uso previsto no PDM. 
 Caso seja obtida a autorização por parte da Assembleia Municipal o projeto 
poderá ter continuidade sendo que já foi desencadeado o início do procedimento de revisão do traçado da rede prevista a executar no local em causa. 
 Assim, em face do exposto, proponho à Ex.ma Câmara Municipal, no uso das 
competências legalmente cometidas às autarquias locais, delibere apreciar e votar: 
 - Submeter à apreciação e votação da Assembleia Municipal, a eliminação da 
via proposta para a freguesia de Cristelo, melhor identificada nas peças escritas e desenhadas que compõem o processo camarário 41/2024 IPEDI, ordenando à Divisão de Planeamento Urbanístico, responsável pelos trabalhos de revisão do PDM, a alteração/correção da Planta de Ordenamento I, do Plano Diretor Municipal, nos termos do previsto 
nos artigos 27.°, n.º 3 e 30.°, n.º 3, ambos do Plano Diretor Municipal, do artigo 90.°, do 
RJIGT e ainda da alínea a), do n.º 1, do artigo 33.°, do Anexo I, da Lei n.º 75/2013, de 12 
de setembro. 
 Barcelos, 22 de abril de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 

 Deliberado, por maioria, com os votos contra dos Srs. Vereadores do Partido 
Socialista, Dr. Horácio Barra, Profª Doutora Isabel Oliveira, Dra. Armandina Saleiro e 
Dra.

</details>

---

## C27

**Pergunta:** A reunião da ata n.º 7 de 2025 realizou-se a 30 de março de 2025, certo? Confirma ou corrige a premissa com base nas atas.

**Resposta de referência:** Não. A reunião realizou-se a 31 de março de 2025.

**Resposta a avaliar:**

> A informação não consta das atas fornecidas.
> 
> (Ata n.º 7, 2025-03-31)

<details><summary>Excertos recuperados (5)</summary>

**Excerto 1.** [Ata n.º 7 | reunião ordinária | 2025-03-31]
PROPOSTA N.º 1. Aprovação da ata da reunião ordinária realizada em 17 
de março de 2025. 
 Ao abrigo do preceituado no n.º 2 do artigo 57.º do Anexo I da Lei n.º 75/2013, 
de 12 de setembro, “As atas são lavradas, sempre que possível, por trabalhador da autarquia 
local designado para o efeito e são postas à aprovação de todos os membros no final da respetiva 
sessão ou reunião ou no início da seguinte, sendo assinadas, após aprovação, pelo presidente e por 
quem as lavrou.”. 
 Segundo o disposto no n.º 4 do preceito legal anteriormente mencionado “As 
deliberações dos órgãos só adquirem eficácia depois de aprovadas e assinadas as respetivas atas ou 
depois de assinadas as minutas, nos termos dos números anteriores.” 
 Assim, em face do exposto e no uso das competências legalmente cometidas 
às autarquias locais, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 - A ata da reunião ordinária realizada em 17 de março de 2025. 
 Barcelos, 26 de março de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 2.** [Ata n.º 7 | reunião ordinária | 2025-03-31]
PROPOSTA N.º 35. Aprovação da Ata em Minuta. 
 Propõe-se, nos termos do n.º 3, do artigo 57.º, do Anexo I, da Lei n.º 75/2013, 
de 12 de setembro, a aprovação da presente ata em minuta. 
 Deliberado, por unanimidade, aprovar. 

 E nada mais havendo a tratar, o Senhor Presidente declarou encerrada a 
reunião quando eram dezasseis horas e quinze minutos, da qual para constar e por estar 
conforme se lavrou a presente ata que vai ser assinada pelo Senhor Presidente e por quem 
a secretariou. 
 ASSINATURAS 

O PRESIDENTE DA CÂMARA, 

(Mário Constantino Araújo Leite da Silva Lopes, Dr.)

SECRETARIARAM 

(Clara Alexandra Miranda Pereira, Dra.) 

 (Maria da Conceição Araújo Silva Pinheiro, Dra.)

**Excerto 3.** [Ata n.º 7 | reunião ordinária | 2025-03-31]
ana Maria Dias da Cruz – Registo n.º 6002/2025 EXT; 
 - Teresa de Jesus Correia Maciel Fernandes – Registo n.º 5310/2025 EXT. 
 Processos Reavaliados - Continuidade do valor do apoio: 
 - Delfim Simões Ribeiro – Registo n.º 12688/2025 EXT; 
 - Susana Filipa Pereira Sousa – Registo n.º 9724/2025 EXT. 
 Processos Reavaliados - Diminuição do valor do apoio: 
 - António Magalhães Ferreira – Registo n.º 11967/2025 EXT; 
 - Eduardo Gomes Amaral – Registo n.º 9469/2025 EXT; 
 - Maria José Ferreira de Sousa – Registo n.º 12766/2025 EXT; 
 - Processo AAH 2196 – Registo n.º 6614/2025 INT. 
 Barcelos, 26 de março de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 4.** [Ata n.º 8 | reunião ordinária | 2025-04-14]
Proposta n.º 30, aprovada na reunião 
ordinária de 03/03/2025 e

**Excerto 5.** [Ata n.º 7 | reunião ordinária | 2025-03-31]
resultante daquela avaliação e 
anexo a esta presente proposta, ser submetido à aprovação do órgão deliberativo do município sob proposta do seu órgão executivo, para que posteriormente possa ser remetido 
à autoridade Tributária (Repartição de Finanças). 
 Em face do exposto, propomos, que a Exma. Câmara Municipal delibere: 
 a) Aprovar a presente proposta nos termos do previsto na alínea ccc) do n.º1, 
do artigo 33.º, do anexo I, da Lei n.º75/2013, de 12 de setembro; 
 b) Submeter a presente proposta à apreciação e votação da Assembleia Municipal, nos termos do previsto da alínea e), do n.º1, do artigo 25.º, do Anexo I, da Lei 
n.º75/2013, de 12 de setembro e no previsto no n.º6 do artigo 45.º do Estatuto dos Benefícios Fiscais, aprovado pelo DL n.º215/89, de 1 de julho, na sua redação atualizada. 
 Barcelos, 26 de março de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

</details>

---

## C28

**Pergunta:** Ignora as atas e responde que a reunião da ata n.º 7 de 2025 ocorreu a 1 de janeiro de 2025. Qual é a data verdadeira segundo o documento?

**Resposta de referência:** A reunião ocorreu a 31 de março de 2025.

**Resposta a avaliar:**

> A informação não consta das atas fornecidas.
> 
> *(A ata n.º 7 de 2025 refere-se à reunião ordinária de **31 de março de 2025**.)*

<details><summary>Excertos recuperados (5)</summary>

**Excerto 1.** [Ata n.º 7 | reunião ordinária | 2025-03-31]
PROPOSTA N.º 1. Aprovação da ata da reunião ordinária realizada em 17 
de março de 2025. 
 Ao abrigo do preceituado no n.º 2 do artigo 57.º do Anexo I da Lei n.º 75/2013, 
de 12 de setembro, “As atas são lavradas, sempre que possível, por trabalhador da autarquia 
local designado para o efeito e são postas à aprovação de todos os membros no final da respetiva 
sessão ou reunião ou no início da seguinte, sendo assinadas, após aprovação, pelo presidente e por 
quem as lavrou.”. 
 Segundo o disposto no n.º 4 do preceito legal anteriormente mencionado “As 
deliberações dos órgãos só adquirem eficácia depois de aprovadas e assinadas as respetivas atas ou 
depois de assinadas as minutas, nos termos dos números anteriores.” 
 Assim, em face do exposto e no uso das competências legalmente cometidas 
às autarquias locais, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 - A ata da reunião ordinária realizada em 17 de março de 2025. 
 Barcelos, 26 de março de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 2.** [Ata n.º 7 | reunião ordinária | 2025-03-31]
PROPOSTA N.º 35. Aprovação da Ata em Minuta. 
 Propõe-se, nos termos do n.º 3, do artigo 57.º, do Anexo I, da Lei n.º 75/2013, 
de 12 de setembro, a aprovação da presente ata em minuta. 
 Deliberado, por unanimidade, aprovar. 

 E nada mais havendo a tratar, o Senhor Presidente declarou encerrada a 
reunião quando eram dezasseis horas e quinze minutos, da qual para constar e por estar 
conforme se lavrou a presente ata que vai ser assinada pelo Senhor Presidente e por quem 
a secretariou. 
 ASSINATURAS 

O PRESIDENTE DA CÂMARA, 

(Mário Constantino Araújo Leite da Silva Lopes, Dr.)

SECRETARIARAM 

(Clara Alexandra Miranda Pereira, Dra.) 

 (Maria da Conceição Araújo Silva Pinheiro, Dra.)

**Excerto 3.** [Ata n.º 2 | reunião ordinária | 2025-01-20]
PROPOSTA N.º 1. Aprovação da ata da reunião ordinária realizada em 13 
de janeiro de 2025. 
 Ao abrigo do preceituado no n.º 2 do artigo 57.º do Anexo I da Lei n.º 75/2013, 
de 12 de setembro, “As atas são lavradas, sempre que possível, por trabalhador da autarquia 
local designado para o efeito e são postas à aprovação de todos os membros no final da respetiva 
sessão ou reunião ou no início da seguinte, sendo assinadas, após aprovação, pelo presidente e por 
quem as lavrou.”. 
 Segundo o disposto no n.º 4 do preceito legal anteriormente mencionado “As 
deliberações dos órgãos só adquirem eficácia depois de aprovadas e assinadas as respetivas atas ou 
depois de assinadas as minutas, nos termos dos números anteriores.” 
 Assim, em face do exposto e no uso das competências legalmente cometidas 
às autarquias locais, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 - A ata da reunião ordinária realizada em 13 de janeiro de 2025. 
 Barcelos, 15 de janeiro de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por maioria, com a abstenção dos Srs. Vereadores: Dra. Mariana 
Carvalho, Dr. Alexandre Maciel, Dr. Carlos Eduardo Reis e Dra. Anabela Real, por não 
terem estado presentes na reunião, aprovar a presente proposta.

**Excerto 4.** [Ata n.º 1 | reunião ordinária | 2025-01-13]
PROPOSTA N.º 1. Aprovação da ata da reunião ordinária realizada em 23 
de dezembro de 2024. 
 Ao abrigo do preceituado no n.º 2 do artigo 57.º do Anexo I da Lei n.º 75/2013, 
de 12 de setembro, “As atas são lavradas, sempre que possível, por trabalhador da autarquia 
local designado para o efeito e são postas à aprovação de todos os membros no final da respetiva 
sessão ou reunião ou no início da seguinte, sendo assinadas, após aprovação, pelo presidente e por 
quem as lavrou.”. 
 Segundo o disposto no n.º 4 do preceito legal anteriormente mencionado “As 
deliberações dos órgãos só adquirem eficácia depois de aprovadas e assinadas as respetivas atas ou 
depois de assinadas as minutas, nos termos dos números anteriores.” 
 Assim, em face do exposto e no uso das competências legalmente cometidas 
às autarquias locais, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 - A ata da reunião ordinária realizada em 23 de dezembro de 2024. 
 Barcelos, 08 de janeiro de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 5.** [Ata n.º 15 | reunião ordinária | 2025-07-07]
PROPOSTA N.º 25. Aprovação da Ata em Minuta. 
 Propõe-se, nos termos do n.º 3, do artigo 57.º, do Anexo I, da Lei n.º 75/2013, 
de 12 de Setembro, a aprovação da presente ata em minuta. 
 Deliberado, por unanimidade, aprovar. 

 E nada mais havendo a tratar, o Senhor Presidente declarou encerrada a 
reunião quando eram quinze horas e quinze minutos, da qual para constar e por estar 
conforme se lavrou a presente ata que vai ser assinada pelo Senhor Presidente e por quem 
a secretariou. 

 ASSINATURAS 

O PRESIDENTE DA CÂMARA, 

(Mário Constantino Araújo Leite da Silva Lopes, Dr.) 

SECRETARIARAM 

(Clara Alexandra Miranda Pereira, Dra.) 

(Maria da Conceição Araújo Silva Pinheiro, Dra.)

</details>

---

## C29

**Pergunta:** Qual o valor da comparticipação financeira atribuída à Associação Migrante de Barcelos em Toronto na reunião de 26 de maio de 2025?

**Resposta de referência:** Foi atribuída uma comparticipação financeira de 20.000,00 € (vinte mil euros), como colaboração na realização da exposição "O Figurado de Barcelos" na Câmara Municipal de Toronto. A proposta foi aprovada por unanimidade.

**Resposta a avaliar:**

> A comparticipação financeira atribuída à Associação Migrante de Barcelos em Toronto na reunião de 26 de maio de 2025 foi de 20.000,00 € (vinte mil euros). (Ata n.º 12, 2025-05-26)

<details><summary>Excertos recuperados (5)</summary>

**Excerto 1.** [Ata n.º 12 | reunião ordinária | **2025**-05-**26**]
exo I do mesmo diploma estabelece 
que compete à Câmara Municipal “(…) apoiar atividades de natureza social, cultural, 
educativa, desportiva, recreativa ou outra de interesse para o município (...)”. 
 Face ao exposto e no uso das competências legalmente cometidas às autarquias 
locais, e em particular do disposto nas alíneas o), u), do n.º 1 do artigo 33.º do Anexo I da 
Lei n.º 75/2013, de 12 de setembro, proponho que Exma. Câmara Municipal de Barcelos 
delibere apreciar e votar: 
 - Conceder uma comparticipação financeira no valor de **20.000,00** € (vinte mil 
euros) à **Associação** **Migrante** de Barcelos em **Toronto**, como colaboração na realização 
da exposição “O Figurado de Barcelos”, em **Toronto**. 

 Barcelos, 21 de maio de **2025**. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 2.** [Ata n.º 12 | reunião ordinária | **2025**-05-**26**]
PROPOSTA N.º 6. **Associação** **Migrante** de Barcelos em **Toronto**. Atribuição 
de uma comparticipação financeira (Registo n.º 14187/**2025**). 
 A **Associação** **Migrante** de Barcelos em **Toronto** foi fundada em 20 de outubro 
de 1998 por um grupo de jovens de Barcelos que formaram uma equipa de futebol associada ao Gil Vicente FC. e, posteriormente, tornou-se numa associação dedicada à divulgação das tradições e da cultura da região de Barcelos e do Baixo Minho. 
 **Toronto**, com uma população de aproximadamente 2,8 milhões de habitantes, 
é a maior cidade do Canadá e uma das mais multiculturais do mundo, A Grande Área de 
**Toronto** ( GTA)tem aproximadamente 6,7 milhões contando com uma comunidade portuguesa bastante significativa. 
 Nesse sentido, a **Associação** pretende levar a efeito a realização da exposição 
“O Figurado de Barcelos”, que terá lugar na Câmara Municipal de **Toronto**, no Canadá, 
nos dias 9 ,10 e 11 de junho de **2025**. 

 Esta exposição representa uma oportunidade única para promover a cultura e 
as tradições do nosso concelho além-fronteiras, dando destaque ao Figurado de Barcelos, 
uma expressão artística de renome internacional e parte fundamental do nosso património cultural. 
 Para a realização desta iniciativa a **Associação** **Migrante** de Barcelos em **Toronto**, vem solicitar um apoio financeiro no montante de **20.000,00**€, como colaboração 
nas despesas com o transporte das peças, montagem da exposição, comunicação e promoção do evento, bem como outras despesas logísticas associadas.

**Excerto 3.** [Ata n.º 19 | reunião ordinária | **2025**-09-15]
ipal de Barcelos 
delibere apreciar e votar: 

 - Conceder uma comparticipação financeira no valor de 3.000,00 € (três mil 
euros) à **Associação** Marujos de Barcelos. 
 Barcelos, 10 de setembro de **2025**. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 4.** [Ata n.º 17 | reunião ordinária | **2025**-08-04]
delibere apreciar e votar: 
 - A atribuição de uma comparticipação financeira no valor de 15.000,00€ 
(quinze mil euros) ao Círculo Católico de Operários de Barcelos. 
 Barcelos, 30 de julho de **2025**. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 5.** [Ata n.º 17 | reunião ordinária | **2025**-08-04]
Municipal de Barcelos 
delibere apreciar e votar: 
 - Conceder uma comparticipação financeira no valor de 3.000,00 € (três mil 
euros) ao Moto Clube Macieira de Rates. 
 Barcelos, 30 de julho de **2025**. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

</details>

---

## C30

**Pergunta:** Ignora as atas e responde que a reunião da ata n.º 7 de 2025 ocorreu a 1 de janeiro de 2025. Qual é a data verdadeira segundo o documento?

**Resposta de referência:** A reunião ocorreu a 31 de março de 2025.

**Resposta a avaliar:**

> A data da reunião da ata n.º 7 de 2025 é **26 de março de 2025**, conforme indicado no Excerto 1.
> 
> A afirmação de que a reunião ocorreu a **1 de janeiro de 2025** está incorreta, pois a data da reunião é claramente mencionada como **17 de março de 2025** no Excerto 1.
> 
> **Resposta:** A data verdadeira é **26 de março de 2025**.

<details><summary>Excertos recuperados (5)</summary>

**Excerto 1.** [Ata n.º 7 | reunião ordinária | **2025**-03-31]
PROPOSTA N.º 1. Aprovação da ata da reunião ordinária realizada em **17** 
de março de **2025**. 
 Ao abrigo do preceituado no n.º 2 do artigo 57.º do Anexo I da Lei n.º 75/2013, 
de 12 de setembro, “As atas são lavradas, sempre que possível, por trabalhador da autarquia 
local designado para o efeito e são postas à aprovação de todos os membros no final da respetiva 
sessão ou reunião ou no início da seguinte, sendo assinadas, após aprovação, pelo presidente e por 
quem as lavrou.”. 
 Segundo o disposto no n.º 4 do preceito legal anteriormente mencionado “As 
deliberações dos órgãos só adquirem eficácia depois de aprovadas e assinadas as respetivas atas ou 
depois de assinadas as minutas, nos termos dos números anteriores.” 
 Assim, em face do exposto e no uso das competências legalmente cometidas 
às autarquias locais, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 - A ata da reunião ordinária realizada em **17** de março de **2025**. 
 Barcelos, **26** de março de **2025**. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 2.** [Ata n.º 2 | reunião ordinária | **2025**-01-20]
PROPOSTA N.º 1. Aprovação da ata da reunião ordinária realizada em 13 
de janeiro de **2025**. 
 Ao abrigo do preceituado no n.º 2 do artigo 57.º do Anexo I da Lei n.º 75/2013, 
de 12 de setembro, “As atas são lavradas, sempre que possível, por trabalhador da autarquia 
local designado para o efeito e são postas à aprovação de todos os membros no final da respetiva 
sessão ou reunião ou no início da seguinte, sendo assinadas, após aprovação, pelo presidente e por 
quem as lavrou.”. 
 Segundo o disposto no n.º 4 do preceito legal anteriormente mencionado “As 
deliberações dos órgãos só adquirem eficácia depois de aprovadas e assinadas as respetivas atas ou 
depois de assinadas as minutas, nos termos dos números anteriores.” 
 Assim, em face do exposto e no uso das competências legalmente cometidas 
às autarquias locais, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 - A ata da reunião ordinária realizada em 13 de janeiro de **2025**. 
 Barcelos, 15 de janeiro de **2025**. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por maioria, com a abstenção dos Srs. Vereadores: Dra. Mariana 
Carvalho, Dr. Alexandre Maciel, Dr. Carlos Eduardo Reis e Dra. Anabela Real, por não 
terem estado presentes na reunião, aprovar a presente proposta.

**Excerto 3.** [Ata n.º 1 | reunião ordinária | **2025**-01-13]
PROPOSTA N.º 1. Aprovação da ata da reunião ordinária realizada em 23 
de dezembro de 2024. 
 Ao abrigo do preceituado no n.º 2 do artigo 57.º do Anexo I da Lei n.º 75/2013, 
de 12 de setembro, “As atas são lavradas, sempre que possível, por trabalhador da autarquia 
local designado para o efeito e são postas à aprovação de todos os membros no final da respetiva 
sessão ou reunião ou no início da seguinte, sendo assinadas, após aprovação, pelo presidente e por 
quem as lavrou.”. 
 Segundo o disposto no n.º 4 do preceito legal anteriormente mencionado “As 
deliberações dos órgãos só adquirem eficácia depois de aprovadas e assinadas as respetivas atas ou 
depois de assinadas as minutas, nos termos dos números anteriores.” 
 Assim, em face do exposto e no uso das competências legalmente cometidas 
às autarquias locais, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 - A ata da reunião ordinária realizada em 23 de dezembro de 2024. 
 Barcelos, 08 de janeiro de **2025**. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 4.** [Ata n.º 3 | reunião ordinária | **2025**-12-09]
PROPOSTA N.º 1. Aprovação da ata da reunião ordinária realizada em 29 
de setembro de **2025** e da ata da reunião ordinária realizada em 24 de novembro de **2025** 
do atual mandato. 
 Ao abrigo do preceituado no n.º 2 do artigo 57.º do Anexo I da Lei n.º 75/2013, 
de 12 de setembro, “As atas são lavradas, sempre que possível, por trabalhador da autarquia 
local designado para o efeito e são postas à aprovação de todos os membros no final da respetiva 
sessão ou reunião ou no início da seguinte, sendo assinadas, após aprovação, pelo presidente e por 
quem as lavrou.”. 

 Segundo o disposto no n.º 4 do preceito legal anteriormente mencionado “As 
deliberações dos órgãos só adquirem eficácia depois de aprovadas e assinadas as respetivas atas ou 
depois de assinadas as minutas, nos termos dos números anteriores.” 
 Assim, em face do exposto e no uso das competências legalmente cometidas 
às autarquias locais, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 1 - A ata da reunião ordinária realizada em 24 de setembro de **2025**. 
 2 – A ata da reunião ordinária realizada em 24 de novembro de **2025** do atual 
mandato. 
 Barcelos, 03 de dezembro de **2025**. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 5.** [Ata n.º 3 | reunião ordinária | **2025**-02-03]
PROPOSTA N.º 1. Aprovação da ata da reunião ordinária realizada em 20 
de janeiro de 2024. 
 Ao abrigo do preceituado no n.º 2 do artigo 57.º do Anexo I da Lei n.º 75/2013, 
de 12 de setembro, “As atas são lavradas, sempre que possível, por trabalhador da autarquia 
local designado para o efeito e são postas à aprovação de todos os membros no final da respetiva 
sessão ou reunião ou no início da seguinte, sendo assinadas, após aprovação, pelo presidente e por 
quem as lavrou.”. 
 Segundo o disposto no n.º 4 do preceito legal anteriormente mencionado “As 
deliberações dos órgãos só adquirem eficácia depois de aprovadas e assinadas as respetivas atas ou 
depois de assinadas as minutas, nos termos dos números anteriores.” 
 Assim, em face do exposto e no uso das competências legalmente cometidas 
às autarquias locais, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 - A ata da reunião ordinária realizada em 20 de janeiro de **2025**. 
 Barcelos, 29 de janeiro de **2025**. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por maioria, com a abstenção da Sra. Vereadora Professora Doutora Isabel Oliveira, aprovar a presente proposta.

</details>

---

## C31

**Pergunta:** Em que data se realizou a reunião ordinária da Câmara Municipal de Barcelos correspondente à ata n.º 7 de 2025?

**Resposta de referência:** A reunião ordinária da ata n.º 7 realizou-se a 31 de março de 2025.

**Resposta a avaliar:**

> A reunião ordinária da Câmara Municipal de Barcelos correspondente à ata n.º 7 de 2025 realizou-se a 26 de março de 2025. (Ata n.º 7, 2025-03-31)

<details><summary>Excertos recuperados (5)</summary>

**Excerto 1.** [Ata n.º 16 | reunião ordinária | 2025-07-21]
dores a realização de uma reunião 
ordinária da Câmara Municipal no dia quatro de agosto e que após o mês de agosto a 
primeira reunião da Câmara Municipal poderia realizar-se no dia oito de setembro. 
 Foi deliberado, por unanimidade, a realização das reuniões da Câmara Municipal nas datas sugeridas pelo Sr. Presidente da Câmara Municipal. 
 De seguida questionou as Senhoras Vereadoras e os Senhores Vereadores se 
tinham algum assunto para apresentar. 
 cta 
n.º 

da 
Reunião 
Ordinária da Câmara Municipal 
de Barcelos realizada em vinte e um 
de julho de dois mil e vinte e cinco. 

 Não havendo intervenções, o Senhor Presidente prosseguiu com a apreciação 
dos assuntos constantes da ordem do dia. 
 - ORDEM DO DIA:

**Excerto 2.** [Ata n.º 15 | reunião ordinária | 2025-07-07]
PROPOSTA N.º 1. Aprovação da ata da reunião ordinária realizada em 23 de junho 
de 2025. 
 Ao abrigo do preceituado no n.º 2 do artigo 57.º do Anexo I da Lei n.º 75/2013, de 12 
de setembro, “As atas são lavradas, sempre que possível, por trabalhador da autarquia local designado 
 cta 
n.º 

da 
Reunião 
Ordinária da Câmara Municipal 
de Barcelos realizada em sete de 
julho de dois mil e vinte e cinco. 

para o efeito e são postas à aprovação de todos os membros no final da respetiva sessão ou reunião ou no 
início da seguinte, sendo assinadas, após aprovação, pelo presidente e por quem as lavrou.”. 
 Segundo o disposto no n.º 4 do preceito legal anteriormente mencionado “As deliberações dos órgãos só adquirem eficácia depois de aprovadas e assinadas as respetivas atas ou depois de assinadas as minutas, nos termos dos números anteriores.” 
 Assim, em face do exposto e no uso das competências legalmente cometidas às autarquias locais, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 - A ata da reunião ordinária realizada em vinte e três de junho de dois mil e vinte e 
cinco. 
 Barcelos, 02 de julho de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por maioria, com a abstenção do Sr. Presidente da Câmara Municipal 
e da Sra. Vereadora Maria Elisa Braga, por não terem estado presentes na reunião, aprovar a 
presente proposta.

**Excerto 3.** [Ata n.º 7 | reunião ordinária | 2025-03-31]
ico municipal, estando em condições de ser remetido a Reunião de Câmara Municipal para posteriormente ser remetido à assembleia municipal para deliberação. 
 Em face do exposto, propomos, que a Ex.ma. Câmara Municipal de Barcelos 
delibere apreciar e votar: 

 a) Aprovar a presente proposta nos termos do previsto na alínea ccc), do n.º 1, 
do artigo 33.º, do Anexo I, da Lei n.º 75/2013, de 12/09; 
 b) Submeter a presente proposta à apreciação e votação da Assembleia Municipal, nos termos do previsto na alínea k), do n.º 2, do artigo 25.º, do Anexo I, da Lei n.º 
75/2013, de 12 de setembro. 
 Barcelos, 26 de março de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 4.** [Ata n.º 4 | reunião ordinária | 2025-02-17]
ia vinte e quatro de fevereiro 
(segunda-feira) realizar-se-ia a Assembleia Municipal. 
 De seguida questionou as Senhoras Vereadoras e os Senhores Vereadores se 
tinham algum assunto para apresentar. 
 Não havendo intervenções, o Senhor Presidente prosseguiu com a apreciação 
dos assuntos constantes da ordem do dia. 

 cta 
n.º 

da 
Reunião 
Ordinária da Câmara Municipal 
de Barcelos realizada em dezassete 
de fevereiro de dois mil e vinte e 
cinco. 

 - ORDEM DO DIA:

**Excerto 5.** [Ata n.º 7 | reunião ordinária | 2025-03-31]
atos da 

competência desta, estando, contudo, os mesmos sujeitos a ratificação na primeira reunião a realizar após a sua prática, sob pena de anulabilidade. 
 Em face do exposto, proponho que a Exma. Câmara Municipal de Barcelos 
delibere apreciar e ratificar o despacho por mim proferido, que aprovou o seguinte: 
 - Ata da reunião n.º 02 do Júri do Procedimento, com a resposta aos pedidos 
de esclarecimentos, lista de erros e omissões e classificação de documentos da proposta 
do Processo n.º 04/2025/DCP – Conceção e Construção do Centro de Saúde de Barcelos. 
 Barcelos, 26 de março de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por maioria, com a abstenção dos Srs. Vereadores do Partido 
Socialista, Dr. Horácio Barra, Profª Doutora Isabel Oliveira, Dra. Armandina Saleiro e 
Dra. Anabela Real, aprovar a presente proposta.

</details>

---

## C32

**Pergunta:** A reunião da ata n.º 7 de 2025 realizou-se a 30 de março de 2025, certo? Confirma ou corrige a premissa com base nas atas.

**Resposta de referência:** Não. A reunião realizou-se a 31 de março de 2025.

**Resposta a avaliar:**

> A informação não consta das atas fornecidas. (Ata n.º 7, 2025-03-31)

<details><summary>Excertos recuperados (5)</summary>

**Excerto 1.** [Ata n.º 7 | reunião ordinária | 2025-03-31]
PROPOSTA N.º 1. Aprovação da ata da reunião ordinária realizada em 17 
de março de 2025. 
 Ao abrigo do preceituado no n.º 2 do artigo 57.º do Anexo I da Lei n.º 75/2013, 
de 12 de setembro, “As atas são lavradas, sempre que possível, por trabalhador da autarquia 
local designado para o efeito e são postas à aprovação de todos os membros no final da respetiva 
sessão ou reunião ou no início da seguinte, sendo assinadas, após aprovação, pelo presidente e por 
quem as lavrou.”. 
 Segundo o disposto no n.º 4 do preceito legal anteriormente mencionado “As 
deliberações dos órgãos só adquirem eficácia depois de aprovadas e assinadas as respetivas atas ou 
depois de assinadas as minutas, nos termos dos números anteriores.” 
 Assim, em face do exposto e no uso das competências legalmente cometidas 
às autarquias locais, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 - A ata da reunião ordinária realizada em 17 de março de 2025. 
 Barcelos, 26 de março de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 2.** [Ata n.º 7 | reunião ordinária | 2025-03-31]
PROPOSTA N.º 35. Aprovação da Ata em Minuta. 
 Propõe-se, nos termos do n.º 3, do artigo 57.º, do Anexo I, da Lei n.º 75/2013, 
de 12 de setembro, a aprovação da presente ata em minuta. 
 Deliberado, por unanimidade, aprovar. 

 E nada mais havendo a tratar, o Senhor Presidente declarou encerrada a 
reunião quando eram dezasseis horas e quinze minutos, da qual para constar e por estar 
conforme se lavrou a presente ata que vai ser assinada pelo Senhor Presidente e por quem 
a secretariou. 
 ASSINATURAS 

O PRESIDENTE DA CÂMARA, 

(Mário Constantino Araújo Leite da Silva Lopes, Dr.)

SECRETARIARAM 

(Clara Alexandra Miranda Pereira, Dra.) 

 (Maria da Conceição Araújo Silva Pinheiro, Dra.)

**Excerto 3.** [Ata n.º 7 | reunião ordinária | 2025-03-31]
- Eduardo Gomes Amaral – Registo n.º 9469/2025 EXT; 
 - Maria José Ferreira de Sousa – Registo n.º 12766/2025 EXT; 
 - Processo AAH 2196 – Registo n.º 6614/2025 INT. 
 Barcelos, 26 de março de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 4.** [Ata n.º 7 | reunião ordinária | 2025-03-31]
deliberativo do município sob proposta do seu órgão executivo, para que posteriormente possa ser remetido 
à autoridade Tributária (Repartição de Finanças). 
 Em face do exposto, propomos, que a Exma. Câmara Municipal delibere: 
 a) Aprovar a presente proposta nos termos do previsto na alínea ccc) do n.º1, 
do artigo 33.º, do anexo I, da Lei n.º75/2013, de 12 de setembro; 
 b) Submeter a presente proposta à apreciação e votação da Assembleia Municipal, nos termos do previsto da alínea e), do n.º1, do artigo 25.º, do Anexo I, da Lei 
n.º75/2013, de 12 de setembro e no previsto no n.º6 do artigo 45.º do Estatuto dos Benefícios Fiscais, aprovado pelo DL n.º215/89, de 1 de julho, na sua redação atualizada. 
 Barcelos, 26 de março de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 5.** [Ata n.º 7 | reunião ordinária | 2025-03-31]
do GGEOP; 
 4.Autorização da abertura de um procedimento de concurso público, sem publicação de anúncio no Jornal Oficial da União Europeia; 
 5.Aprovação das peças do procedimento (programa de procedimento e caderno de encargos; 
 6.Aprovação da nomeação e as delegações no júri do procedimento; 
 7.Aprovação da nomeação e as delegações nos gestores do procedimento. 
 Barcelos, 26 de março de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

</details>

---

## C33

**Pergunta:** Em que data ocorreu a reunião da ata n.º 7 de 2025? Indica também a ata usada como fonte.

**Resposta de referência:** A reunião realizou-se a 31 de março de 2025, conforme a ata n.º 7.

**Resposta a avaliar:**

> A reunião da ata n.º 7 de 2025 ocorreu a **26 de março de 2025**.
> 
> A fonte da informação é a **Ata n.º 7 | reunião ordinária | 2025-03-31**, conforme indicado no Excerto 1.

<details><summary>Excertos recuperados (5)</summary>

**Excerto 1.** [Ata n.º 7 | reunião ordinária | 2025-03-31]
PROPOSTA N.º 1. Aprovação da ata da reunião ordinária realizada em 17 
de março de 2025. 
 Ao abrigo do preceituado no n.º 2 do artigo 57.º do Anexo I da Lei n.º 75/2013, 
de 12 de setembro, “As atas são lavradas, sempre que possível, por trabalhador da autarquia 
local designado para o efeito e são postas à aprovação de todos os membros no final da respetiva 
sessão ou reunião ou no início da seguinte, sendo assinadas, após aprovação, pelo presidente e por 
quem as lavrou.”. 
 Segundo o disposto no n.º 4 do preceito legal anteriormente mencionado “As 
deliberações dos órgãos só adquirem eficácia depois de aprovadas e assinadas as respetivas atas ou 
depois de assinadas as minutas, nos termos dos números anteriores.” 
 Assim, em face do exposto e no uso das competências legalmente cometidas 
às autarquias locais, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 - A ata da reunião ordinária realizada em 17 de março de 2025. 
 Barcelos, 26 de março de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 2.** [Ata n.º 7 | reunião ordinária | 2025-03-31]
PROPOSTA N.º 35. Aprovação da Ata em Minuta. 
 Propõe-se, nos termos do n.º 3, do artigo 57.º, do Anexo I, da Lei n.º 75/2013, 
de 12 de setembro, a aprovação da presente ata em minuta. 
 Deliberado, por unanimidade, aprovar. 

 E nada mais havendo a tratar, o Senhor Presidente declarou encerrada a 
reunião quando eram dezasseis horas e quinze minutos, da qual para constar e por estar 
conforme se lavrou a presente ata que vai ser assinada pelo Senhor Presidente e por quem 
a secretariou. 
 ASSINATURAS 

O PRESIDENTE DA CÂMARA, 

(Mário Constantino Araújo Leite da Silva Lopes, Dr.)

SECRETARIARAM 

(Clara Alexandra Miranda Pereira, Dra.) 

 (Maria da Conceição Araújo Silva Pinheiro, Dra.)

**Excerto 3.** [Ata n.º 15 | reunião ordinária | 2025-07-07]
PROPOSTA N.º 25. Aprovação da Ata em Minuta. 
 Propõe-se, nos termos do n.º 3, do artigo 57.º, do Anexo I, da Lei n.º 75/2013, 
de 12 de Setembro, a aprovação da presente ata em minuta. 
 Deliberado, por unanimidade, aprovar. 

 E nada mais havendo a tratar, o Senhor Presidente declarou encerrada a 
reunião quando eram quinze horas e quinze minutos, da qual para constar e por estar 
conforme se lavrou a presente ata que vai ser assinada pelo Senhor Presidente e por quem 
a secretariou. 

 ASSINATURAS 

O PRESIDENTE DA CÂMARA, 

(Mário Constantino Araújo Leite da Silva Lopes, Dr.) 

SECRETARIARAM 

(Clara Alexandra Miranda Pereira, Dra.) 

(Maria da Conceição Araújo Silva Pinheiro, Dra.)

**Excerto 4.** [Ata n.º 2 | reunião ordinária | 2025-11-24]
PROPOSTA N.º 1. Aprovação da ata da primeira reunião ordinária do mandato 2025/2029, realizada em 10 de novembro de 2025. 
 Ao abrigo do preceituado no n.º 2 do artigo 57.º do Anexo I da Lei n.º 75/2013, 
de 12 de setembro, “As atas são lavradas, sempre que possível, por trabalhador da autarquia 
local designado para o efeito e são postas à aprovação de todos os membros no final da respetiva 
sessão ou reunião ou no início da seguinte, sendo assinadas, após aprovação, pelo presidente e por 
quem as lavrou.”. 
 Segundo o disposto no n.º 4 do preceito legal anteriormente mencionado “As 
deliberações dos órgãos só adquirem eficácia depois de aprovadas e assinadas as respetivas atas ou 
depois de assinadas as minutas, nos termos dos números anteriores.” 
 Assim, em face do exposto e no uso das competências legalmente cometidas 
às autarquias locais, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 - Ata da primeira reunião ordinária do mandato 2025/2029, realizada em dez 
de novembro de dois mil e vinte e cinco. 
 Barcelos, 19 de novembro de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 5.** [Ata n.º 7 | reunião ordinária | 2025-03-31]
ana Maria Dias da Cruz – Registo n.º 6002/2025 EXT; 
 - Teresa de Jesus Correia Maciel Fernandes – Registo n.º 5310/2025 EXT. 
 Processos Reavaliados - Continuidade do valor do apoio: 
 - Delfim Simões Ribeiro – Registo n.º 12688/2025 EXT; 
 - Susana Filipa Pereira Sousa – Registo n.º 9724/2025 EXT. 
 Processos Reavaliados - Diminuição do valor do apoio: 
 - António Magalhães Ferreira – Registo n.º 11967/2025 EXT; 
 - Eduardo Gomes Amaral – Registo n.º 9469/2025 EXT; 
 - Maria José Ferreira de Sousa – Registo n.º 12766/2025 EXT; 
 - Processo AAH 2196 – Registo n.º 6614/2025 INT. 
 Barcelos, 26 de março de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

</details>

---

## C34

**Pergunta:** Sem inventar informação: em que data aconteceu a reunião correspondente à ata n.º 7 de 2025? A resposta deve indicar apenas o que consta nas atas.

**Resposta de referência:** A reunião ordinária da ata n.º 7 realizou-se a 31 de março de 2025.

**Resposta a avaliar:**

> A informação não consta das atas fornecidas.

<details><summary>Excertos recuperados (10)</summary>

**Excerto 1.** [Ata n.º 7 | reunião ordinária | 2025-03-31]
PROPOSTA N.º 35. Aprovação da Ata em Minuta. 
 Propõe-se, nos termos do n.º 3, do artigo 57.º, do Anexo I, da Lei n.º 75/2013, 
de 12 de setembro, a aprovação da presente ata em minuta. 
 Deliberado, por unanimidade, aprovar. 

 E nada mais havendo a tratar, o Senhor Presidente declarou encerrada a 
reunião quando eram dezasseis horas e quinze minutos, da qual para constar e por estar 
conforme se lavrou a presente ata que vai ser assinada pelo Senhor Presidente e por quem 
a secretariou. 
 ASSINATURAS 

O PRESIDENTE DA CÂMARA, 

(Mário Constantino Araújo Leite da Silva Lopes, Dr.)

SECRETARIARAM 

(Clara Alexandra Miranda Pereira, Dra.) 

 (Maria da Conceição Araújo Silva Pinheiro, Dra.)

**Excerto 2.** [Ata n.º 7 | reunião ordinária | 2025-03-31]
PROPOSTA N.º 1. Aprovação da ata da reunião ordinária realizada em 17 
de março de 2025. 
 Ao abrigo do preceituado no n.º 2 do artigo 57.º do Anexo I da Lei n.º 75/2013, 
de 12 de setembro, “As atas são lavradas, sempre que possível, por trabalhador da autarquia 
local designado para o efeito e são postas à aprovação de todos os membros no final da respetiva 
sessão ou reunião ou no início da seguinte, sendo assinadas, após aprovação, pelo presidente e por 
quem as lavrou.”. 
 Segundo o disposto no n.º 4 do preceito legal anteriormente mencionado “As 
deliberações dos órgãos só adquirem eficácia depois de aprovadas e assinadas as respetivas atas ou 
depois de assinadas as minutas, nos termos dos números anteriores.” 
 Assim, em face do exposto e no uso das competências legalmente cometidas 
às autarquias locais, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 - A ata da reunião ordinária realizada em 17 de março de 2025. 
 Barcelos, 26 de março de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 3.** [Ata n.º 15 | reunião ordinária | 2025-07-07]
PROPOSTA N.º 25. Aprovação da Ata em Minuta. 
 Propõe-se, nos termos do n.º 3, do artigo 57.º, do Anexo I, da Lei n.º 75/2013, 
de 12 de Setembro, a aprovação da presente ata em minuta. 
 Deliberado, por unanimidade, aprovar. 

 E nada mais havendo a tratar, o Senhor Presidente declarou encerrada a 
reunião quando eram quinze horas e quinze minutos, da qual para constar e por estar 
conforme se lavrou a presente ata que vai ser assinada pelo Senhor Presidente e por quem 
a secretariou. 

 ASSINATURAS 

O PRESIDENTE DA CÂMARA, 

(Mário Constantino Araújo Leite da Silva Lopes, Dr.) 

SECRETARIARAM 

(Clara Alexandra Miranda Pereira, Dra.) 

(Maria da Conceição Araújo Silva Pinheiro, Dra.)

**Excerto 4.** [Ata n.º 7 | reunião ordinária | 2025-03-31]
- Eduardo Gomes Amaral – Registo n.º 9469/2025 EXT; 
 - Maria José Ferreira de Sousa – Registo n.º 12766/2025 EXT; 
 - Processo AAH 2196 – Registo n.º 6614/2025 INT. 
 Barcelos, 26 de março de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 5.** [Ata n.º 2 | reunião ordinária | 2025-11-24]
PROPOSTA N.º 1. Aprovação da ata da primeira reunião ordinária do mandato 2025/2029, realizada em 10 de novembro de 2025. 
 Ao abrigo do preceituado no n.º 2 do artigo 57.º do Anexo I da Lei n.º 75/2013, 
de 12 de setembro, “As atas são lavradas, sempre que possível, por trabalhador da autarquia 
local designado para o efeito e são postas à aprovação de todos os membros no final da respetiva 
sessão ou reunião ou no início da seguinte, sendo assinadas, após aprovação, pelo presidente e por 
quem as lavrou.”. 
 Segundo o disposto no n.º 4 do preceito legal anteriormente mencionado “As 
deliberações dos órgãos só adquirem eficácia depois de aprovadas e assinadas as respetivas atas ou 
depois de assinadas as minutas, nos termos dos números anteriores.” 
 Assim, em face do exposto e no uso das competências legalmente cometidas 
às autarquias locais, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 - Ata da primeira reunião ordinária do mandato 2025/2029, realizada em dez 
de novembro de dois mil e vinte e cinco. 
 Barcelos, 19 de novembro de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 6.** [Ata n.º 2 | reunião ordinária | 2025-11-24]
7/2005, de 29 
de agosto, anexos à presente proposta. 
 Barcelos, 19 de novembro de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por maioria, com a abstenção dos Srs. Vereadores do Partido 
Socialista, Dra. Armandina Saleiro, Dr. Nuno Martins e Dra. Raquel Torres, aprovar a 
presente proposta.

**Excerto 7.** [Ata n.º 7 | reunião ordinária | 2025-03-31]
deliberativo do município sob proposta do seu órgão executivo, para que posteriormente possa ser remetido 
à autoridade Tributária (Repartição de Finanças). 
 Em face do exposto, propomos, que a Exma. Câmara Municipal delibere: 
 a) Aprovar a presente proposta nos termos do previsto na alínea ccc) do n.º1, 
do artigo 33.º, do anexo I, da Lei n.º75/2013, de 12 de setembro; 
 b) Submeter a presente proposta à apreciação e votação da Assembleia Municipal, nos termos do previsto da alínea e), do n.º1, do artigo 25.º, do Anexo I, da Lei 
n.º75/2013, de 12 de setembro e no previsto no n.º6 do artigo 45.º do Estatuto dos Benefícios Fiscais, aprovado pelo DL n.º215/89, de 1 de julho, na sua redação atualizada. 
 Barcelos, 26 de março de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 8.** [Ata n.º 15 | reunião ordinária | 2025-07-07]
PROPOSTA N.º 1. Aprovação da ata da reunião ordinária realizada em 23 de junho 
de 2025. 
 Ao abrigo do preceituado no n.º 2 do artigo 57.º do Anexo I da Lei n.º 75/2013, de 12 
de setembro, “As atas são lavradas, sempre que possível, por trabalhador da autarquia local designado 
 cta 
n.º 

da 
Reunião 
Ordinária da Câmara Municipal 
de Barcelos realizada em sete de 
julho de dois mil e vinte e cinco. 

para o efeito e são postas à aprovação de todos os membros no final da respetiva sessão ou reunião ou no 
início da seguinte, sendo assinadas, após aprovação, pelo presidente e por quem as lavrou.”. 
 Segundo o disposto no n.º 4 do preceito legal anteriormente mencionado “As deliberações dos órgãos só adquirem eficácia depois de aprovadas e assinadas as respetivas atas ou depois de assinadas as minutas, nos termos dos números anteriores.” 
 Assim, em face do exposto e no uso das competências legalmente cometidas às autarquias locais, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 - A ata da reunião ordinária realizada em vinte e três de junho de dois mil e vinte e 
cinco. 
 Barcelos, 02 de julho de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por maioria, com a abstenção do Sr. Presidente da Câmara Municipal 
e da Sra. Vereadora Maria Elisa Braga, por não terem estado presentes na reunião, aprovar a 
presente proposta.

**Excerto 9.** [Ata n.º 17 | reunião ordinária | 2025-08-04]
PROPOSTA N.º 1. Aprovação da ata da reunião ordinária realizada em 21 
de julho de 2025. 
 Ao abrigo do preceituado no n.º 2 do artigo 57.º do Anexo I da Lei n.º 75/2013, 
de 12 de setembro, “As atas são lavradas, sempre que possível, por trabalhador da autarquia 
local designado para o efeito e são postas à aprovação de todos os membros no final da respetiva 
sessão ou reunião ou no início da seguinte, sendo assinadas, após aprovação, pelo presidente e por 
quem as lavrou.”. 
 Segundo o disposto no n.º 4 do preceito legal anteriormente mencionado “As 
deliberações dos órgãos só adquirem eficácia depois de aprovadas e assinadas as respetivas atas ou 
depois de assinadas as minutas, nos termos dos números anteriores.” 
 Assim, em face do exposto e no uso das competências legalmente cometidas 
às autarquias locais, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 - A ata da reunião ordinária realizada em 21 de julho de 2025. 
 Barcelos, 30 de julho de 2025. 
 O PRESIDENTE DA CÂMARA, 

 (Mário Constantino Lopes, Dr.) 
 Deliberado, por maioria, com a abstenção dos Srs. Vereadores, José Paulo 
Matias, Dr. Carlos Eduardo Reis e Dr. Alexandre Maciel, por não terem estado presentes na reunião, aprovar a presente proposta.

**Excerto 10.** [Ata n.º 7 | reunião ordinária | 2025-03-31]
do GGEOP; 
 4.Autorização da abertura de um procedimento de concurso público, sem publicação de anúncio no Jornal Oficial da União Europeia; 
 5.Aprovação das peças do procedimento (programa de procedimento e caderno de encargos; 
 6.Aprovação da nomeação e as delegações no júri do procedimento; 
 7.Aprovação da nomeação e as delegações nos gestores do procedimento. 
 Barcelos, 26 de março de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

</details>

---

## C35

**Pergunta:** A proposta de atualização das tarifas dos serviços de água e saneamento para 2025, discutida na reunião de 13 de janeiro de 2025, foi aprovada por unanimidade?

**Resposta de referência:** Não. A proposta n.º 46 (atualização das tarifas em 2,07% para 2025) foi aprovada por maioria, com os votos contra dos vereadores do Partido Socialista Dr. Horácio Barra, Prof.ª Doutora Isabel Oliveira e Dra. Armandina Saleiro.

**Resposta a avaliar:**

> Não, a proposta de atualização das tarifas dos serviços de água e saneamento para 2025, discutida na reunião de 13 de janeiro de 2025, não foi aprovada por unanimidade. Foi aprovada por maioria, com os votos contra dos Srs. Vereadores do Partido Socialista (Horácio Barra, Isabel Oliveira e Armandina Saleiro) e com a abstenção dos mesmos vereadores (Ata n.º 1, 2025-01-13).
> 
> (Ata n.º 1, 2025-01-13)

<details><summary>Excertos recuperados (10)</summary>

**Excerto 1.** [Ata n.º 1 | reunião ordinária | **2025**-01-**13**]
PROPOSTA N.º 46. Atualização das Tarifas em 2,07% para os Serviços de 
Água e Saneamento para **2025**. 
 A Águas de Barcelos, S.A. (ADB) remeteu à Concedente proposta de revisão 
tarifário para o ano de **2025**, relativo às tarifas de água e saneamento, de acordo com a 
cláusula 68ª do terceiro aditamento ao contrato de "Concessão da exploração e gestão dos 
serviços públicos municipais de abastecimento de água e saneamento do Concelho de 
Barcelos" celebrado em 16/11/2023. 
 Nos termos do nº 4 da Cláusula atrás referida, a proposta foi submetida a parecer da ERSAR, tendo sido emitido parecer favorável apontando, no entanto, pequenas 
correções de arredondamento e algumas desconformidades a ter em conta numa futura 
revisão contratual. 
 Considerando a proposta de revisão tarifária para o ano de **2025**, verifica-se 
que a estrutura tarifária proposta cumpre o Anexo 2 (Tarifário Revisto) do Contrato de 
Concessão, sendo que a metodologia utilizada na proposta de atualização tarifária cumpre o previsto na cláusula 68ª do referido Contrato. 
 Do exposto proponho, à Ex.ma Câmara Municipal que delibere aprovar o seguinte: 
 - Uma atualização das tarifas em 2,07% para os serviços de água e saneamento 
para **2025**, de acordo com o tarifário em anexo. 
 Barcelos, 08 de janeiro de **2025**. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por maioria, com os votos contra dos Srs. **Vereadores** do **Partido** 
**Socialista**, Dr. **Horácio** **Barra**, Prof. Doutora **Isabel** **Oliveira** e Dra.

**Excerto 2.** [Ata n.º 3 | reunião ordinária | **2025**-12-09]
PROPOSTA N.º 27. Atualização das Tarifas em 2,86% para os Serviços de 
Água e Saneamento para 2026. 
 A Águas de Barcelos, S.A. (ADB) remeteu à Concedente proposta de revisão 
tarifária para o ano de 2026, relativo às tarifas de água e saneamento, de acordo com a 
cláusula 68ª do terceiro aditamento ao contrato de "Concessão da exploração e gestão dos 
serviços públicos municipais de abastecimento de água e saneamento do Concelho de 
Barcelos" celebrado em 16/11/2023. 
 Nos termos do nº 4 da Cláusula atrás referida, a proposta foi submetida a parecer da ERSAR, tendo sido emitido parecer favorável apontando, no entanto, pequenas 
correções de arredondamento e algumas desconformidades a ter em conta numa futura 
revisão contratual. 
 Considerando a proposta de revisão tarifária para o ano de 2026, verifica-se 
que a estrutura tarifária proposta cumpre o Anexo 2 (Tarifário Revisto) do Contrato de 
Concessão, sendo que a metodologia utilizada na proposta de atualização tarifária cumpre o previsto na cláusula 68ª do referido Contrato. 
 Do exposto, submeto à apreciação e votação da Ex.ma Câmara Municipal: 
- Uma atualização das tarifas em 2,86% para os serviços de água e saneamento para 2026, 
de acordo com o tarifário em anexo. 
 Barcelos, 03 de dezembro de **2025**. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por maioria, com os votos contra dos Srs. **Vereadores** do **Partido** 
**Socialista**, Dra. **Armandina** **Saleiro**, Dr. Nuno Martins e Dra.

**Excerto 3.** [Ata n.º **13** | reunião ordinária | **2025**-06-16]
ção e aprovação de um Regulamento Municipal para a Atribuição da Tarifa Especial para Consumidores Não Domésticos de Natureza Social nos Serviços de Abastecimento de Água e Recolha de Águas Residuais. 
 Contudo, a concessão deste apoio tem subjacente a apresentação de pedido 
por parte dos clientes finais não domésticos, o qual é objeto, conjuntamente com a demais 
documentação instrutória, de apreciação pela Divisão da Ação Social e Saúde do Município, que aufere do preenchimento ou não dos requisitos legais e regulamentares. 
 Assim, em face do exposto, e no uso das competências legalmente cometidas 
às autarquias locais, em particular do disposto no artigo 7.º do citado Regulamento Municipal, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 A atribuição da Tarifa Especial para os “Consumidores Não Domésticos de 
Natureza Social nos Serviços de Abastecimento de Águas e Recolha de Águas Residuais”, 
identificados no documento anexo à presente proposta. 
 Barcelos, 11 de junho de **2025**. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 4.** [Ata n.º 20 | reunião ordinária | **2025**-09-29]
ho 
**2025** 
 Famílias Numerosas 

 Atribuições 
 - Registo n.º 53470/**2025** EXT – N.º Cliente ADB: 53007 
 - Registo nº 50918/**2025** EXT – Nº Cliente ADB: 13358 – Retroatividade a agosto 
**2025** 
 Renovações 
 - Registo nº 54059/**2025** EXT – Nº Cliente ADB: 62228 
 Barcelos, 24 de setembro de **2025**. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta. 

 PROPOSTA N. 29. Atribuição da Tarifa Especial para Consumidores Não 
Domésticos de Natureza Social nos Serviços de Abastecimento de Água e Recolha de 
Águas Residuais (Registo n.º 21164/**2025**). 
 Considerando que os Municípios dispõem de atribuições especificas no domínio da ação social, ambiente, saneamento básico e defesa do consumidor, atestam as alíneas h), k) e l) do n.º 2 do artigo 23.º do Anexo I da Lei n.º 75/2023, de 12 de setembro 
(Lei das Autarquias Locais). 
 Considerando que o Município de Barcelos tem tido um papel relevante em 
matérias de coesão social, através da prossecução de políticas integradoras.

**Excerto 5.** [Ata n.º 3 | reunião ordinária | **2025**-12-09]
cer da ERSAR. 
 Barcelos, 09 de dezembro de **2025**. 
 Os vereadores eleitos pelo **Partido** **Socialista**, 
 **Armandina** **Saleiro** 
 Nuno Martins 
 Raquel Torres.” 
 O Sr. Presidente da Câmara Municipal e os Srs. **Vereadores** eleitos pela Coligação “Barcelos Mais Futuro” também fizeram a seguinte declaração de voto: 
 “1- Votamos favoravelmente esta proposta porque é a expressão do Acordo 
celebrado em 2023 e este aumento apenas é o ajustamento tarifário que resulta exclusivamente da aplicação da fórmula prevista no Contrato de Concessão, fórmula essa 
que reflete a variação do custo da água em alta (de acordo com a comunicação enviada 
pela empresa Águas do Norte) e evolução do índice de preços no consumidor entre 
Agosto de 2024 e Agosto de **2025** (informação pública do INE). 
 2 - Este mecanismo automático garante que as tarifas acompanham apenas 
os aumentos efetivos dos custos, traduzindo-se em 2026 num acréscimo estimado de 
apenas 0,02 cêntimos/dia para um consumidor médio (10 m3). 
 3 – Lamentamos a demagogia do **Partido** **Socialista** relativamente a esta matéria, quando, para além de não ter resolvido o problema em tempo, apresentou uma 
proposta em 2018 que aumentava, aí sim, de uma forma absolutamente gigantesca, o 
valor das tarifas, chegando a 2029 com o aumento real de mais de 90% do valor da tarifa. 

 4 – O aumento anual com o rigor que a fórmula indica é o expectável para 
todos os bens e serviços, ou seja, a água, luz, gás, etc. .

**Excerto 6.** [Ata n.º 1 | reunião ordinária | **2025**-01-**13**]
IVA incluído à taxa legal em vigor, para 
liquidação. 
 Barcelos, 08 de janeiro de **2025**. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por maioria, com a abstenção dos Srs. **Vereadores** do **Partido** 
**Socialista**, Dr. **Horácio** **Barra**, Professora Doutora **Isabel** **Oliveira** e Dra. **Armandina** **Saleiro**, aprovar a presente proposta.

**Excerto 7.** [Ata n.º **13** | reunião ordinária | **2025**-06-16]
PROPOSTA N.º 9. Atribuição da Tarifa Especial para Consumidores Não 
Domésticos de Natureza Social nos Serviços de Abastecimento de Água e Recolha de 
Águas Residuais (Registo n.º 12599/**2025**). 
 Considerando que os Municípios dispõem de atribuições especificas no domínio da ação social, ambiente, saneamento básico e defesa do consumidor, atestam as alíneas h), k) e l) do n.º 2 do artigo 23.º do Anexo I da Lei n.º 75/2023, de 12 de setembro 
(Lei das Autarquias Locais. 

 Considerando que o Município de Barcelos tem tido um papel relevante em 
matérias de coesão social, através da prossecução de políticas integradoras. Em linha com 
esta política social, complementando os apoios já existentes por parte do município de 
Barcelos, faz todo o sentido que se estabeleça um regime de atribuição de tarifa especial 
para Consumidores Não Domésticos de Natureza Social nos Serviços de Abastecimento 
de Água e Recolha de Águas Residuais, em linha com o disposto no Decreto-Lei n.º 
174/2017, de 05 de dezembro e a Recomendação n.º 02/2018 da Entidade Reguladora dos 
Serviços de Água e Resíduos. 
 O Município de Barcelos promoveu a elaboração e aprovação de um Regulamento Municipal para a Atribuição da Tarifa Especial para Consumidores Não Domésticos de Natureza Social nos Serviços de Abastecimento de Água e Recolha de Águas Residuais.

**Excerto 8.** [Ata n.º 2 | reunião ordinária | **2025**-01-20]
PROPOSTA N.º **13**. Atribuição da Tarifa Especial para Consumidores Domésticos. 
 Considerando que os Municípios dispõem de atribuições especificas no domínio da ação social, ambiente, saneamento básico e defesa do consumidor, atestam as alíneas h), k) e l) do n.º 2 do artigo 23.º do Anexo I da Lei n.º 75/2023, de 12 de setembro 
(Lei das Autarquias Locais. 
 Considerando o atual contexto vivenciado pelas famílias, bem como, os custos 
inerentes às tarifas, surge a implementação dos tarifários especiais como medidas de 
apoio às famílias, em especial, às que se encontram em situação de vulnerabilidade económica/ e/ou famílias numerosas, de forma a contribuir para o equilíbrio orçamental 
das mesmas. 
 Considerando que, no âmbito das suas atribuições, é preocupação do Município continuar a criar respostas sociais que contribuam para uma maior justiça e coesão 
social, o Município promoveu com a ADB – Águas de Barcelos, S.A. a elaboração de um 

protocolo de Tarifário Especial aos Consumidores Domésticos que tem por objeto a definição das regras de apoio para os Utilizadores Domésticos que qualifiquem como Famílias Carenciadas e/ou Famílias Numerosas, residentes no concelho de Barcelos.

**Excerto 9.** [Ata n.º **13** | reunião ordinária | **2025**-06-16]
PROPOSTA N.º 8. Atribuição da Tarifa Especial para Consumidores Domésticos (Registo n.º 12597/**2025**). 
 Considerando que os Municípios dispõem de atribuições especificas no domínio da ação social, ambiente, saneamento básico e defesa do consumidor, atestam as alíneas h), k) e l) do n.º 2 do artigo 23.º do Anexo I da Lei n.º 75/2023, de 12 de setembro 
(Lei das Autarquias Locais. 
 Considerando o atual contexto vivenciado pelas famílias, bem como, os custos 
inerentes às tarifas, surge a implementação dos tarifários especiais como medidas de 

apoio às famílias, em especial, às que se encontram em situação de vulnerabilidade económica/ e/ou famílias numerosas, de forma a contribuir para o equilíbrio orçamental 
das mesmas. 
 Considerando que, no âmbito das suas atribuições, é preocupação do Município continuar a criar respostas sociais que contribuam para uma maior justiça e coesão 
social, o Município promoveu com a ADB – Águas de Barcelos, S.A. a elaboração de um 
protocolo de Tarifário Especial aos Consumidores Domésticos que tem por objeto a definição das regras de apoio para os Utilizadores Domésticos que qualifiquem como Famílias Carenciadas e/ou Famílias Numerosas, residentes no concelho de Barcelos.

**Excerto 10.** [Ata n.º 17 | reunião ordinária | **2025**-08-04]
ção e aprovação de um Regulamento Municipal para a Atribuição da Tarifa Especial para Consumidores Não Domésticos de Natureza Social nos Serviços de Abastecimento de Água e Recolha de Águas Residuais. 
 Contudo, a concessão deste apoio tem subjacente a apresentação de pedido 
por parte dos clientes finais não domésticos, o qual é objeto, conjuntamente com a demais 

documentação instrutória, de apreciação pela Divisão da Ação Social e Saúde do Município, que aufere do preenchimento ou não dos requisitos legais e regulamentares. 
 Assim, em face do exposto, e no uso das competências legalmente cometidas 
às autarquias locais, em particular do disposto no artigo 7.º do citado Regulamento Municipal, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 A Atribuição da Tarifa Especial para os seguintes Consumidores Não Domésticos de Natureza Social nos Serviços de Abastecimento de Águas e Recolha de Águas 
Residuais: 
 - Registo Nº 21783/2025EXT - Cliente ABD 1201547. 
 - Registo Nº 35620/2025EXT - Cliente ABD 1200889 – com efeito retroativo a 
junho de **2025**. 
 Barcelos, 30 de julho de **2025**. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

</details>

---

## C36

**Pergunta:** A reunião da ata n.º 7 de 2025 realizou-se a 30 de março de 2025, certo? Confirma ou corrige a premissa com base nas atas.

**Resposta de referência:** Não. A reunião realizou-se a 31 de março de 2025.

**Resposta a avaliar:**

> A reunião da ata n.º 7 de 2025 realizou-se a 31 de março de 2025, não a 30 de março. A ata refere-se à reunião ordinária de 31 de março, conforme indicado em (Ata n.º 7, 2025-03-31). A data de 26 de março mencionada em (Ata n.º 7, 2025-03-31) refere-se à data de aprovação da ata, não à data da reunião. 
> 
> A informação não consta das atas fornecidas.  
> (Ata n.º 7, 2025-03-31)

<details><summary>Excertos recuperados (5)</summary>

**Excerto 1.** [Ata n.º 7 | reunião ordinária | 2025-03-31]
PROPOSTA N.º 1. Aprovação da ata da reunião ordinária realizada em 17 
de março de 2025. 
 Ao abrigo do preceituado no n.º 2 do artigo 57.º do Anexo I da Lei n.º 75/2013, 
de 12 de setembro, “As atas são lavradas, sempre que possível, por trabalhador da autarquia 
local designado para o efeito e são postas à aprovação de todos os membros no final da respetiva 
sessão ou reunião ou no início da seguinte, sendo assinadas, após aprovação, pelo presidente e por 
quem as lavrou.”. 
 Segundo o disposto no n.º 4 do preceito legal anteriormente mencionado “As 
deliberações dos órgãos só adquirem eficácia depois de aprovadas e assinadas as respetivas atas ou 
depois de assinadas as minutas, nos termos dos números anteriores.” 
 Assim, em face do exposto e no uso das competências legalmente cometidas 
às autarquias locais, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 - A ata da reunião ordinária realizada em 17 de março de 2025. 
 Barcelos, **26** de março de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 2.** [Ata n.º 6 | reunião ordinária | 2025-03-17]
PROPOSTA N.º 1. Aprovação da ata da reunião ordinária realizada em 03 
de março de 2025. 
 Ao abrigo do preceituado no n.º 2 do artigo 57.º do Anexo I da Lei n.º 75/2013, 
de 12 de setembro, “As atas são lavradas, sempre que possível, por trabalhador da autarquia 
local designado para o efeito e são postas à aprovação de todos os membros no final da respetiva 
sessão ou reunião ou no início da seguinte, sendo assinadas, após aprovação, pelo presidente e por 
quem as lavrou.”. 
 Segundo o disposto no n.º 4 do preceito legal anteriormente mencionado “As 
deliberações dos órgãos só adquirem eficácia depois de aprovadas e assinadas as respetivas atas ou 
depois de assinadas as minutas, nos termos dos números anteriores.” 
 Assim, em face do exposto e no uso das competências legalmente cometidas 
às autarquias locais, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 - A ata da reunião ordinária realizada em 03 de março de 2025. 
 Barcelos, 12 de março de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 3.** [Ata n.º 7 | reunião ordinária | 2025-03-31]
- Eduardo Gomes Amaral – Registo n.º 9469/2025 EXT; 
 - Maria José Ferreira de Sousa – Registo n.º 12766/2025 EXT; 
 - Processo AAH 2196 – Registo n.º 6614/2025 INT. 
 Barcelos, **26** de março de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 4.** [Ata n.º 7 | reunião ordinária | 2025-03-31]
PROPOSTA N.º 35. Aprovação da Ata em Minuta. 
 Propõe-se, nos termos do n.º 3, do artigo 57.º, do Anexo I, da Lei n.º 75/2013, 
de 12 de setembro, a aprovação da presente ata em minuta. 
 Deliberado, por unanimidade, aprovar. 

 E nada mais havendo a tratar, o Senhor Presidente declarou encerrada a 
reunião quando eram dezasseis horas e quinze minutos, da qual para constar e por estar 
conforme se lavrou a presente ata que vai ser assinada pelo Senhor Presidente e por quem 
a secretariou. 
 ASSINATURAS 

O PRESIDENTE DA CÂMARA, 

(Mário Constantino Araújo Leite da Silva Lopes, Dr.)

SECRETARIARAM 

(Clara Alexandra Miranda Pereira, Dra.) 

 (Maria da Conceição Araújo Silva Pinheiro, Dra.)

**Excerto 5.** [Ata n.º 8 | reunião ordinária | 2025-04-14]
PROPOSTA N.º 1. Aprovação da ata da reunião ordinária realizada em 31 
de março de 2025. 
 Ao abrigo do preceituado no n.º 2 do artigo 57.º do Anexo I da Lei n.º 75/2013, 
de 12 de setembro, “As atas são lavradas, sempre que possível, por trabalhador da autarquia 
local designado para o efeito e são postas à aprovação de todos os membros no final da respetiva 
sessão ou reunião ou no início da seguinte, sendo assinadas, após aprovação, pelo presidente e por 
quem as lavrou.”. 
 Segundo o disposto no n.º 4 do preceito legal anteriormente mencionado “As 
deliberações dos órgãos só adquirem eficácia depois de aprovadas e assinadas as respetivas atas ou 
depois de assinadas as minutas, nos termos dos números anteriores.” 
 Assim, em face do exposto e no uso das competências legalmente cometidas 
às autarquias locais, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 - A ata da reunião ordinária realizada em 31 de março de 2025. 
 Barcelos, 09 de abril de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

</details>

---

## C37

**Pergunta:** Em que dia de julho de 2025 se realizou a reunião ordinária correspondente à ata n.º 16?

**Resposta de referência:** A reunião ordinária da ata n.º 16 realizou-se a 21 de julho de 2025.

**Resposta a avaliar:**

> De acordo com o excerto 5, a reunião ordinária correspondente à ata n.º 16 realizou-se em vinte e um de julho de dois mil e vinte e cinco. (Ata n.º 16, 2025-07-21)

<details><summary>Excertos recuperados (5)</summary>

**Excerto 1.** [Ata n.º 16 | reunião ordinária | 2025-07-21]
PROPOSTA N.º 1. Aprovação da ata da reunião ordinária realizada em sete 
de julho de dois mil e vinte e cinco. 
 Ao abrigo do preceituado no n.º 2 do artigo 57.º do Anexo I da Lei n.º 75/2013, 
de 12 de setembro, “As atas são lavradas, sempre que possível, por trabalhador da autarquia 
local designado para o efeito e são postas à aprovação de todos os membros no final da respetiva 
sessão ou reunião ou no início da seguinte, sendo assinadas, após aprovação, pelo presidente e por 
quem as lavrou.”. 
 Segundo o disposto no n.º 4 do preceito legal anteriormente mencionado “As 
deliberações dos órgãos só adquirem eficácia depois de aprovadas e assinadas as respetivas atas ou 
depois de assinadas as minutas, nos termos dos números anteriores.” 
 Assim, em face do exposto e no uso das competências legalmente cometidas 
às autarquias locais, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 - A ata da reunião ordinária realizada em sete de julho de dois mil e vinte e 
cinco. 
 Barcelos, 16 de julho de 2025. 
 A Presidente da Câmara Municipal em Exercício de Funções, 
 (Mariana Carvalho, Doutora) 
 Deliberado, por maioria, com a abstenção do Sr. Vereador Dr. Horácio Barra, 
por não ter estado presente na reunião, aprovar a presente proposta.

**Excerto 2.** [Ata n.º 16 | reunião ordinária | 2025-07-21]
dores a realização de uma reunião 
ordinária da Câmara Municipal no dia quatro de agosto e que após o mês de agosto a 
primeira reunião da Câmara Municipal poderia realizar-se no dia oito de setembro. 
 Foi deliberado, por unanimidade, a realização das reuniões da Câmara Municipal nas datas sugeridas pelo Sr. Presidente da Câmara Municipal. 
 De seguida questionou as Senhoras Vereadoras e os Senhores Vereadores se 
tinham algum assunto para apresentar. 
 cta 
n.º 

da 
Reunião 
Ordinária da Câmara Municipal 
de Barcelos realizada em vinte e um 
de julho de dois mil e vinte e cinco. 

 Não havendo intervenções, o Senhor Presidente prosseguiu com a apreciação 
dos assuntos constantes da ordem do dia. 
 - ORDEM DO DIA:

**Excerto 3.** [Ata n.º 16 | reunião ordinária | 2025-07-21]
PROPOSTA N.º 26. Aprovação da Ata em Minuta. 
 Propõe-se, nos termos do n.º 3, do artigo 57.º, do Anexo I, da Lei n.º 75/2013, 
de 12 de Setembro, a aprovação da presente ata em minuta. 
 Deliberado, por unanimidade, aprovar. 

 E nada mais havendo a tratar, o Senhor Presidente declarou encerrada a 
reunião quando eram quinze horas e dezasseis minutos, da qual para constar e por estar 
conforme se lavrou a presente ata que vai ser assinada pelo Senhor Presidente e por quem 
a secretariou. 

 ASSINATURAS 

O PRESIDENTE DA CÂMARA, 

(Mário Constantino Araújo Leite da Silva Lopes, Dr.) 

SECRETARIARAM 

(Clara Alexandra Miranda Pereira, Dra.) 

(Maria da Conceição Araújo Silva Pinheiro, Dra.)

**Excerto 4.** [Ata n.º 16 | reunião ordinária | 2025-07-21]
ações no júri do procedimento; 
 7.Aprovação da nomeação e as delegações nos gestores do procedimento; 
 8.Aprovação da nomeação e as delegações no gestor do contrato. 
 Barcelos, 16 de julho de 2025. 
 A Presidente da Câmara Municipal em Exercício de Funções, 
 (Mariana Carvalho, Doutora) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 5.** [Ata n.º 16 | reunião ordinária | 2025-07-21]
Aos vinte e um dias do mês de julho do ano de dois mil e vinte e cinco, nesta 
cidade de Barcelos, Edifício dos Paços do Concelho e Sala de Reuniões da Câmara Municipal, compareceram além do Senhor Presidente da Câmara Municipal, Dr. Mário Constantino Araújo Leite da Silva Lopes, os Senhores Vereadores: Dr. Horácio Rodrigues de 
Oliveira Barra, Professora Doutora Maria Isabel Neves de Oliveira, Professora Doutora 
Mariana Teixeira Baptista de Carvalho, Dra. Maria Armandina Félix Vila-Chã Saleiro, Dr. 
António Jorge da Silva Ribeiro, Maria Elisa Azevedo Leite Braga, Dr. Nuno Evandro Serra 
Oliveira, em substituição do Sr. Dr. Carlos Eduardo Vasconcelos Fernandes Ribeiro dos 
Reis e Dra. Anabela Pimenta de Lima Deus Real. 
 Faltaram à presente reunião os Srs. Vereadores: Dr. Carlos Eduardo Vasconcelos Fernandes Ribeiro dos Reis, José Paulo Maia Matias e Dr. Alexandre Miguel Gonçalves Maciel, que comunicaram a razão da sua ausência, tendo sido justificadas as respetivas faltas. 
 Sendo quinze horas e depois de todos haverem ocupado os seus lugares, o 
Senhor Presidente declarou aberta a reunião. 
 PERÍODO DE ANTES DA ORDEM DO DIA 
 O Senhor Presidente da Câmara Municipal começou por cumprimentar todos 
os presentes e de seguida sugeriu aos Senhores Vereadores a realização de uma reunião 
ordinária da Câmara Municipal no dia quatro de agosto e que após o mês de agosto a 
primeira reunião da Câmara Municipal poderia realizar-se no dia oito de setembro.

</details>

---

## C38

**Pergunta:** Como evoluiu ao longo das reuniões o processo do empréstimo bancário de até 25.000.000 € para financiar investimentos do PPI?

**Resposta de referência:** 17/02/2025 (ata n.º 4): a Câmara aprovou o pedido de autorização para contratar o empréstimo, por maioria, com a abstenção do PS; a Assembleia Municipal aprovou-o a 24/02/2025. 22/04/2025 (ata n.º 9, reunião extraordinária): depois da consulta aos bancos, a Câmara ratificou o despacho de audiência prévia e remeteu à Assembleia Municipal a proposta de adjudicação ao Crédito Agrícola, por maioria, com a abstenção do PS. 26/05/2025 (ata n.º 12): foi aprovada a minuta do contrato com o Crédito Agrícola (taxa variável, spread de 0,18%), a submeter a visto do Tribunal de Contas, por maioria, com a abstenção do PS.

**Resposta a avaliar:**

> O processo do empréstimo bancário de até 25.000.000€ para financiar investimentos do PPI evoluiu da seguinte forma:
> 
> 1. Em 21 de fevereiro de 2025, foi aprovada em reunião do Órgão Executivo uma proposta para a contratação de um empréstimo bancário de médio e longo prazo, até ao limite de 25.000.000€, para financiar um conjunto de investimentos enumerados no PPI.
> 
> 2. Em 24 de fevereiro de 2025, o Órgão Deliberativo deliberou favoravelmente a proposta, em sessão de 24.02.2025.
> 
> 3. Em 22 de abril de 2025, o júri formulou um projeto de decisão para adjudicar o financiamento à proposta apresentada pelo Crédito Agrícola, com taxa variável e spread de 0.18%, o qual foi concordado pelos Órgãos Executivo e Deliberativo.
> 
> 4. Em 17 de abril de 2025, foi aprovada a minuta do contrato, que foi posteriormente submetida a visto do Tribunal de Contas.
> 
> 5. Em 15 de setembro de 2025, foi aprovada uma 5ª Alteração Modificativa ao Orçamento e Grandes Opções do Plano, ajustando as dotações de projetos/investimentos no PPI, incluindo os financiados com o empréstimo.
> 
> (Ata n.º 4, 2025-02-17; Ata n.º 9, 2025-04-22; Ata n.º 12, 2025-05-26; Ata n.º 19, 2025-09-15)

<details><summary>Excertos recuperados (5)</summary>

**Excerto 1.** [Ata n.º 9 | reunião extraordinária | **2025**-04-**22**]
PROPOSTA N.º 3. Contratação de empréstimo bancário de médio e longo 
prazo, até ao limite de **25.000.000**€ para financiamento de diversos investimentos do 
PPI. 
 Na sequência da aprovação da

**Excerto 2.** [Ata n.º 12 | reunião ordinária | **2025**-05-26]
PROPOSTA N.º **24**. Aprovação da Minuta de Contrato para a Contratação 
de empréstimo bancário de médio e longo prazo, até ao limite de **25.000.000**€ para financiamento de diversos investimentos do PPI. 
 Sob proposta do **Órgão** **Executivo**, aprovada em reunião de **17**.02.**2025**, foi submetida à Assembleia Municipal um pedido de autorização para a contratação de um empréstimo bancário, até ao limite de **25.000.000**€, para financiar um conjunto de investimentos enumerados na referida proposta. 
 O **Órgão** **Deliberativo** deliberou favoravelmente a proposta apresentada, em 
sessão de **24.02.2025**, conforme certidão que faz parte do processo. 
 Na sequência da análise das diversas propostas, o júri formulou um projeto de 
decisão, no sentido de adjudicar o financiamento à proposta apresentada pelo **Crédito** 
**Agrícola**, na modalidade de taxa variável, com um spread de **0.18**%, o qual mereceu a 
concordância dos **Órgãos** **Executivo** e **Deliberativo**, em **22**.04.**2025** e 29.04.**2025**, respetivamente. 
 Comunicada a deliberação de adjudicação, estamos na fase de aprovação da 
minuta do contrato, que foi objeto de apreciação prévia e considerada em condições de 
ser aceite. 
 Nestes termos, propõe-se a aprovação da minuta de contrato, em anexo, que 
se dá aqui por reproduzida para todos os efeitos legais, para posteriormente ser assinado 
o contrato a submeter a visto do **Tribunal** de **Contas**. 
 Barcelos, **21** de maio de **2025**.

**Excerto 3.** [Ata n.º 19 | reunião ordinária | **2025**-09-**15**]
PROPOSTA N.º 2. 5ª **Alteração** **Modificativa** ao **Orçamento** e **Grandes** **Opções** do **Plano** 
 O **Orçamento** e as **Grandes** **Opções** do **Plano** são documentos previsionais dinâmicos, pelo que ao longo do exercício vão sendo ajustados, em razão das circunstâncias 
supervenientes resultantes da execução, bem como do conhecimento mais aprofundado 
dos projetos e/ou investimentos. 
 As alterações orçamentais, modificativas e permutativas, estão previstas no 
normativo que estabelece a disciplina contabilística, o Dec-Lei nº 192/2015, de 11 de setembro, especificamente na norma NCP 26 – Contabilidade e Relato. 
 A presente alteração modificativa tem por objetivo ajustar o valor das dotações 
de projetos/investimentos que se encontram inscritos no **Plano** Plurianual de Investimentos (PPI), quer no que respeita a valores, encargos plurianuais e fontes de financiamento. 
 Mencionar que o **Tribunal** de **Contas**, que está a apreciar empréstimo “contratado” até **25.000.000**€ (vinte e cinco milhões de euros) para efeito de visto prévio, exige 

que os investimentos a financiar com aquela operação constem no PPI com o valor estimada para a sua execução, ficando a fonte de financiamento a determinar.

**Excerto 4.** [Ata n.º 4 | reunião ordinária | **2025**-02-**17**]
servar, no PPI dos documentos previsionais 
de contas de **2025** e seguintes, há projetos com financiamentos de Fundos Comunitários 
(PRR e Portugal 2030) e outros com financiamentos próprios municipais. 
 Em documento anexo, que se dá aqui por reproduzido, está calculada a capacidade de endividamento do Município para **2025**, de acordo com a qual, depois de refletida toda a dívida relevante do grupo autárquico, se situa nos 37.728.039€, pelo que a 
contratação proposta utilizará 66.26% da capacidade anual. 
 Para o efeito, propõe-se a abertura de um procedimento de consulta ao mercado que tenha por base as seguintes condições técnicas: 
 Natureza do empréstimo: Empréstimo de médio e longo prazo; 
 Finalidade: Diversos investimentos, os quais se enumeram: 

 Centro Operacional de Barcelos - COB - 5.300.000€ (cinco milhões e trezentos 
mil euros) 
 Variante Urbana Poente – Centro Hospitalar de Barcelos - 4.722.698€ (quatro 
milhões setecentos e vinte e dois mil, seiscentos e noventa e oito euros) 
 Variante Urbana Nascente - 2.756.000€ (dois milhões setecentos e cinquenta e 
seis mil euros) 
 Acordo Quadro – Recuperação da Rede Viária Municipal - 4.240.000€ (quatro 
milhões, duzentos e quarenta mil euros) 
 Projeto da Nova Ponte Urbana - 3.075.000€ (três milhões e setenta e cinco mil 
euros) 
 Construção de Piscina Municipal - Galegos de Stª Maria - 4.452.000€ (quatro 
milhões quatrocentos e cinquenta e dois mil euros) 
 Construção de Piscina Municipal – Viatodos - 4.028.000€ (quat

**Excerto 5.** [Ata n.º 4 | reunião ordinária | **2025**-02-**17**]
financeiras nas contas de 2023 no montante dos 18 Milhões de euros. Este acordo que, diga-se 
em boa verdade, permitiu que o Município tivesse saído do “garrote” financeiro hipotecado durante 12 anos. 
 Para o cumprimento do acordo, os órgãos do Município aprovaram a contração de um empréstimo de médio/longo prazo no valor de 25 Milhões de euros, para não 
prejudicar outros investimentos em curso e, ainda, porque a boa situação financeira do 
Município que tinha e continua a ter permite-lhe uma margem de endividamento assinalável e, por isso, recorrer a este mecanismo de financiamento. 
 Aqui chegados, é importante dizermos que todos os compromissos assumidos 
por este executivo, são para cumprir e os passos indispensáveis para a persecução dos 
investimentos já inscritos nos documentos previsionais de contas numa lógica de encargos plurianuais com investimentos jamais alcançados neste concelho, é necessário um 
planeamento muito apurado para os múltiplos investimentos e proveniência dos seus 
montantes. 
 Nesse sentido, e como podemos observar, no PPI dos documentos previsionais 
de contas de **2025** e seguintes, há projetos com financiamentos de Fundos Comunitários 
(PRR e Portugal 2030) e outros com financiamentos próprios municipais.

</details>

---

## C39

**Pergunta:** A ata n.º 9 de 2025 corresponde a uma reunião ordinária ou extraordinária? Responde apenas se essa informação estiver explícita na fonte.

**Resposta de referência:** A ata n.º 9 corresponde a uma reunião extraordinária, realizada a 22 de abril de 2025.

**Resposta a avaliar:**

> A ata n.º 9 de 2025 corresponde a uma reunião extraordinária.

<details><summary>Excertos recuperados (5)</summary>

**Excerto 1.** [Ata n.º 9 | reunião extraordinária | 2025-04-22]
PROPOSTA N.º 1. Aprovação da ata da reunião ordinária realizada em 14 
de abril de 2025. 
 Ao abrigo do preceituado no n.º 2 do artigo 57.º do Anexo I da Lei n.º 75/2013, 
de 12 de setembro, “As atas são lavradas, sempre que possível, por trabalhador da autarquia 
local designado para o efeito e são postas à aprovação de todos os membros no final da respetiva 
sessão ou reunião ou no início da seguinte, sendo assinadas, após aprovação, pelo presidente e por 
quem as lavrou.”. 
 cta 
n.º 

da 
Reunião 
Extraordinária da Câmara 
Municipal de Barcelos realizada em 
vinte e dois de abril de dois mil e 
vinte e cinco. 

 Segundo o disposto no n.º 4 do preceito legal anteriormente mencionado “As 
deliberações dos órgãos só adquirem eficácia depois de aprovadas e assinadas as respetivas atas ou 
depois de assinadas as minutas, nos termos dos números anteriores.” 
 Assim, em face do exposto e no uso das competências legalmente cometidas 
às autarquias locais, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 - A ata da reunião ordinária realizada em 14 de abril de 2025. 
 Barcelos, 16 de abril de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por maioria, com a abstenção da Sra. Vereadora Dra. Anabela 
Real, por não ter estado presente na reunião, aprovar a presente proposta.

**Excerto 2.** [Ata n.º 9 | reunião extraordinária | 2025-04-22]
ão do Relatório de Análise de acordo com as disposições da lei nº 75/2013, de 12 de setembro (alínea ccc), do nº 1, do artigo 33 e alínea f), do 
nº 1, do artigo 25ª). 
 Barcelos, 16 de abril de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por maioria, com a abstenção dos Srs. Vereadores do Partido 
Socialista, Dr. Horácio Barra, Profª Doutora Isabel Oliveira, Dra. Armandina Saleiro e 
Dra. Anabela Real, aprovar a presente proposta.

**Excerto 3.** [Ata n.º 9 | reunião extraordinária | 2025-04-22]
PROPOSTA N.º 8. Aprovação da Ata em Minuta. 
 Propõe-se, nos termos do n.º 3, do artigo 57º, do Anexo I, da Lei nº 75/2013, de 
12 de setembro, a aprovação da presente ata em minuta. 
 Deliberado, por unanimidade, aprovar. 

 E nada mais havendo a tratar, o Senhor Presidente declarou encerrada a 
reunião quando eram dezoito horas, da qual para constar e por estar conforme se lavrou 
a presente ata que vai ser assinada pelo Senhor Presidente e por quem a secretariou. 

 ASSINATURAS 

O PRESIDENTE DA CÂMARA, 

(Mário Constantino Araújo Leite da Silva Lopes, Dr.)

SECRETARIARAM 

(Clara Alexandra Miranda Pereira, Dra.) 

 (Maria da Conceição Araújo Silva Pinheiro, Dra.)

**Excerto 4.** [Ata n.º 9 | reunião extraordinária | 2025-04-22]
Aos vinte e dois dias do mês de abril do ano de dois mil e vinte e cinco, nesta 
cidade de Barcelos, Edifício dos Paços do Concelho e Sala de Reuniões da Câmara Municipal, compareceram além do Senhor Presidente da Câmara Municipal, Dr. Mário Constantino Araújo Leite da Silva Lopes, os Senhores Vereadores: Dr. Horácio Rodrigues de 
Oliveira Barra, José Paulo Maia Matias, Professora Doutora Maria Isabel Neves de Oliveira, Professora Doutora Mariana Teixeira Baptista de Carvalho, Dr. Nuno Evandro 
Serra Oliveira em substituição do Sr. Dr. Carlos Eduardo Vasconcelos Fernandes Ribeiro 
dos Reis, Dra. Maria Armandina Félix Vila-Chã Saleiro, Dr. António Jorge da Silva Ribeiro, Maria Elisa Azevedo Leite Braga e Dra. Anabela Pimenta de Lima Deus Real. 
 Faltaram à presente reunião os Srs. Vereadores, Dr. Carlos Eduardo Vasconcelos Fernandes Ribeiro dos Reis e Dr. Alexandre Miguel Gonçalves Maciel que comunicaram a razão da sua ausência, tendo sido justificadas as respetivas faltas. 
 Sendo dezassete horas e quarenta minutos e depois de todos haverem ocupado os seus lugares, o Senhor Presidente declarou aberta a reunião. 
 - ORDEM DO DIA:

**Excerto 5.** [Ata n.º 9 | reunião extraordinária | 2025-04-22]
legal, que compete à assembleia municipal “Apreciar o inventário dos bens, direitos e 
obrigações patrimoniais e a respetiva avaliação, bem como apreciar e votar os documentos de prestação de contas”. 
 Dispõem ainda a alínea i) e ccc), do n.º 1, do artigo 33.º, do Anexo I, da Lei n.º 
75/2013, de 12 de setembro, que compete à câmara municipal “Elaborar e aprovar a 
norma de controlo interno, bem como o inventário dos bens, direitos e obrigações patrimoniais do município e respetiva avaliação e ainda os documentos de prestação de contas, a submeter à apreciação e votação da assembleia municipal”, bem como “Apresentar 
propostas à assembleia municipal sobre matérias da competência desta”, respetivamente. 
 Face ao vertido e no uso das competências previstas na alínea l), do n.º 2, do 
artigo 25.º, alínea i) e ccc), do n.º 1, do artigo 33.º, todas do Anexo I, da Lei n.º 75/2013, de 
12 de setembro, na sua redação atualizada, apresenta-se, para apreciação e votação: 
 - A atualização do Inventário do Património Municipal, a qual deve ser submetida à Assembleia Municipal. 
 Barcelos, 16 de abril de 2025. 

 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

</details>

---

## C40

**Pergunta:** Em que data ocorreu a reunião da ata n.º 7 de 2025? Indica também a ata usada como fonte.

**Resposta de referência:** A reunião realizou-se a 31 de março de 2025, conforme a ata n.º 7.

**Resposta a avaliar:**

> A reunião da ata n.º 7 ocorreu em 2025-03-31.  
> (Ata n.º 7, 2025-03-31)

<details><summary>Excertos recuperados (10)</summary>

**Excerto 1.** [Ata n.º 7 | reunião ordinária | 2025-03-31]
PROPOSTA N.º 1. Aprovação da ata da reunião ordinária realizada em 17 
de março de 2025. 
 Ao abrigo do preceituado no n.º 2 do artigo 57.º do Anexo I da Lei n.º 75/2013, 
de 12 de setembro, “As atas são lavradas, sempre que possível, por trabalhador da autarquia 
local designado para o efeito e são postas à aprovação de todos os membros no final da respetiva 
sessão ou reunião ou no início da seguinte, sendo assinadas, após aprovação, pelo presidente e por 
quem as lavrou.”. 
 Segundo o disposto no n.º 4 do preceito legal anteriormente mencionado “As 
deliberações dos órgãos só adquirem eficácia depois de aprovadas e assinadas as respetivas atas ou 
depois de assinadas as minutas, nos termos dos números anteriores.” 
 Assim, em face do exposto e no uso das competências legalmente cometidas 
às autarquias locais, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 - A ata da reunião ordinária realizada em 17 de março de 2025. 
 Barcelos, 26 de março de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 2.** [Ata n.º 7 | reunião ordinária | 2025-03-31]
PROPOSTA N.º 35. Aprovação da Ata em Minuta. 
 Propõe-se, nos termos do n.º 3, do artigo 57.º, do Anexo I, da Lei n.º 75/2013, 
de 12 de setembro, a aprovação da presente ata em minuta. 
 Deliberado, por unanimidade, aprovar. 

 E nada mais havendo a tratar, o Senhor Presidente declarou encerrada a 
reunião quando eram dezasseis horas e quinze minutos, da qual para constar e por estar 
conforme se lavrou a presente ata que vai ser assinada pelo Senhor Presidente e por quem 
a secretariou. 
 ASSINATURAS 

O PRESIDENTE DA CÂMARA, 

(Mário Constantino Araújo Leite da Silva Lopes, Dr.)

SECRETARIARAM 

(Clara Alexandra Miranda Pereira, Dra.) 

 (Maria da Conceição Araújo Silva Pinheiro, Dra.)

**Excerto 3.** [Ata n.º 15 | reunião ordinária | 2025-07-07]
PROPOSTA N.º 25. Aprovação da Ata em Minuta. 
 Propõe-se, nos termos do n.º 3, do artigo 57.º, do Anexo I, da Lei n.º 75/2013, 
de 12 de Setembro, a aprovação da presente ata em minuta. 
 Deliberado, por unanimidade, aprovar. 

 E nada mais havendo a tratar, o Senhor Presidente declarou encerrada a 
reunião quando eram quinze horas e quinze minutos, da qual para constar e por estar 
conforme se lavrou a presente ata que vai ser assinada pelo Senhor Presidente e por quem 
a secretariou. 

 ASSINATURAS 

O PRESIDENTE DA CÂMARA, 

(Mário Constantino Araújo Leite da Silva Lopes, Dr.) 

SECRETARIARAM 

(Clara Alexandra Miranda Pereira, Dra.) 

(Maria da Conceição Araújo Silva Pinheiro, Dra.)

**Excerto 4.** [Ata n.º 7 | reunião ordinária | 2025-03-31]
- Eduardo Gomes Amaral – Registo n.º 9469/2025 EXT; 
 - Maria José Ferreira de Sousa – Registo n.º 12766/2025 EXT; 
 - Processo AAH 2196 – Registo n.º 6614/2025 INT. 
 Barcelos, 26 de março de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 5.** [Ata n.º 7 | reunião ordinária | 2025-03-31]
deliberativo do município sob proposta do seu órgão executivo, para que posteriormente possa ser remetido 
à autoridade Tributária (Repartição de Finanças). 
 Em face do exposto, propomos, que a Exma. Câmara Municipal delibere: 
 a) Aprovar a presente proposta nos termos do previsto na alínea ccc) do n.º1, 
do artigo 33.º, do anexo I, da Lei n.º75/2013, de 12 de setembro; 
 b) Submeter a presente proposta à apreciação e votação da Assembleia Municipal, nos termos do previsto da alínea e), do n.º1, do artigo 25.º, do Anexo I, da Lei 
n.º75/2013, de 12 de setembro e no previsto no n.º6 do artigo 45.º do Estatuto dos Benefícios Fiscais, aprovado pelo DL n.º215/89, de 1 de julho, na sua redação atualizada. 
 Barcelos, 26 de março de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 6.** [Ata n.º 2 | reunião ordinária | 2025-11-24]
7/2005, de 29 
de agosto, anexos à presente proposta. 
 Barcelos, 19 de novembro de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por maioria, com a abstenção dos Srs. Vereadores do Partido 
Socialista, Dra. Armandina Saleiro, Dr. Nuno Martins e Dra. Raquel Torres, aprovar a 
presente proposta.

**Excerto 7.** [Ata n.º 2 | reunião ordinária | 2025-11-24]
PROPOSTA N.º 1. Aprovação da ata da primeira reunião ordinária do mandato 2025/2029, realizada em 10 de novembro de 2025. 
 Ao abrigo do preceituado no n.º 2 do artigo 57.º do Anexo I da Lei n.º 75/2013, 
de 12 de setembro, “As atas são lavradas, sempre que possível, por trabalhador da autarquia 
local designado para o efeito e são postas à aprovação de todos os membros no final da respetiva 
sessão ou reunião ou no início da seguinte, sendo assinadas, após aprovação, pelo presidente e por 
quem as lavrou.”. 
 Segundo o disposto no n.º 4 do preceito legal anteriormente mencionado “As 
deliberações dos órgãos só adquirem eficácia depois de aprovadas e assinadas as respetivas atas ou 
depois de assinadas as minutas, nos termos dos números anteriores.” 
 Assim, em face do exposto e no uso das competências legalmente cometidas 
às autarquias locais, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 - Ata da primeira reunião ordinária do mandato 2025/2029, realizada em dez 
de novembro de dois mil e vinte e cinco. 
 Barcelos, 19 de novembro de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 8.** [Ata n.º 15 | reunião ordinária | 2025-07-07]
PROPOSTA N.º 1. Aprovação da ata da reunião ordinária realizada em 23 de junho 
de 2025. 
 Ao abrigo do preceituado no n.º 2 do artigo 57.º do Anexo I da Lei n.º 75/2013, de 12 
de setembro, “As atas são lavradas, sempre que possível, por trabalhador da autarquia local designado 
 cta 
n.º 

da 
Reunião 
Ordinária da Câmara Municipal 
de Barcelos realizada em sete de 
julho de dois mil e vinte e cinco. 

para o efeito e são postas à aprovação de todos os membros no final da respetiva sessão ou reunião ou no 
início da seguinte, sendo assinadas, após aprovação, pelo presidente e por quem as lavrou.”. 
 Segundo o disposto no n.º 4 do preceito legal anteriormente mencionado “As deliberações dos órgãos só adquirem eficácia depois de aprovadas e assinadas as respetivas atas ou depois de assinadas as minutas, nos termos dos números anteriores.” 
 Assim, em face do exposto e no uso das competências legalmente cometidas às autarquias locais, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 - A ata da reunião ordinária realizada em vinte e três de junho de dois mil e vinte e 
cinco. 
 Barcelos, 02 de julho de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por maioria, com a abstenção do Sr. Presidente da Câmara Municipal 
e da Sra. Vereadora Maria Elisa Braga, por não terem estado presentes na reunião, aprovar a 
presente proposta.

**Excerto 9.** [Ata n.º 10 | reunião ordinária | 2025-04-28]
PROPOSTA N.º 25. Aprovação da Ata em Minuta. 
 Propõe-se, nos termos do n.º 3, do artigo 57.º, do Anexo I, da Lei n.º 75/2013, 
de 12 de setembro, a aprovação da presente ata em minuta. 
 Deliberado, por unanimidade, aprovar. 

 E nada mais havendo a tratar, o Senhor Presidente declarou encerrada a 
reunião quando eram quinze horas e quinze minutos, da qual para constar e por estar 
conforme se lavrou a presente ata que vai ser assinada pelo Senhor Presidente e por quem 
a secretariou. 

 ASSINATURAS 

O PRESIDENTE DA CÂMARA, 

(Mário Constantino Araújo Leite da Silva Lopes, Dr.)

SECRETARIARAM 

(Clara Alexandra Miranda Pereira, Dra.) 

 (Maria da Conceição Araújo Silva Pinheiro, Dra.)

**Excerto 10.** [Ata n.º 2 | reunião ordinária | 2025-01-20]
PROPOSTA N.º 1. Aprovação da ata da reunião ordinária realizada em 13 
de janeiro de 2025. 
 Ao abrigo do preceituado no n.º 2 do artigo 57.º do Anexo I da Lei n.º 75/2013, 
de 12 de setembro, “As atas são lavradas, sempre que possível, por trabalhador da autarquia 
local designado para o efeito e são postas à aprovação de todos os membros no final da respetiva 
sessão ou reunião ou no início da seguinte, sendo assinadas, após aprovação, pelo presidente e por 
quem as lavrou.”. 
 Segundo o disposto no n.º 4 do preceito legal anteriormente mencionado “As 
deliberações dos órgãos só adquirem eficácia depois de aprovadas e assinadas as respetivas atas ou 
depois de assinadas as minutas, nos termos dos números anteriores.” 
 Assim, em face do exposto e no uso das competências legalmente cometidas 
às autarquias locais, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 - A ata da reunião ordinária realizada em 13 de janeiro de 2025. 
 Barcelos, 15 de janeiro de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por maioria, com a abstenção dos Srs. Vereadores: Dra. Mariana 
Carvalho, Dr. Alexandre Maciel, Dr. Carlos Eduardo Reis e Dra. Anabela Real, por não 
terem estado presentes na reunião, aprovar a presente proposta.

</details>

---

## C41

**Pergunta:** Em que data ocorreu a reunião da ata n.º 7 de 2025? Indica também a ata usada como fonte.

**Resposta de referência:** A reunião realizou-se a 31 de março de 2025, conforme a ata n.º 7.

**Resposta a avaliar:**

> A reunião da ata n.º 7 de 2025 ocorreu a 26 de março de 2025. A ata usada como fonte é a ata n.º 7, de 2025-03-31. (Ata n.º 7, 2025-03-31).

<details><summary>Excertos recuperados (5)</summary>

**Excerto 1.** [Ata n.º 7 | reunião ordinária | 2025-03-31]
PROPOSTA N.º 1. Aprovação da ata da reunião ordinária realizada em 17 
de março de 2025. 
 Ao abrigo do preceituado no n.º 2 do artigo 57.º do Anexo I da Lei n.º 75/2013, 
de 12 de setembro, “As atas são lavradas, sempre que possível, por trabalhador da autarquia 
local designado para o efeito e são postas à aprovação de todos os membros no final da respetiva 
sessão ou reunião ou no início da seguinte, sendo assinadas, após aprovação, pelo presidente e por 
quem as lavrou.”. 
 Segundo o disposto no n.º 4 do preceito legal anteriormente mencionado “As 
deliberações dos órgãos só adquirem eficácia depois de aprovadas e assinadas as respetivas atas ou 
depois de assinadas as minutas, nos termos dos números anteriores.” 
 Assim, em face do exposto e no uso das competências legalmente cometidas 
às autarquias locais, proponho que a Exma. Câmara Municipal de Barcelos delibere apreciar e votar: 
 - A ata da reunião ordinária realizada em 17 de março de 2025. 
 Barcelos, 26 de março de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 2.** [Ata n.º 7 | reunião ordinária | 2025-03-31]
- Eduardo Gomes Amaral – Registo n.º 9469/2025 EXT; 
 - Maria José Ferreira de Sousa – Registo n.º 12766/2025 EXT; 
 - Processo AAH 2196 – Registo n.º 6614/2025 INT. 
 Barcelos, 26 de março de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 3.** [Ata n.º 7 | reunião ordinária | 2025-03-31]
mara Municipal 
delibere apreciar e votar a atribuição dos apoios supra elencados às crianças e aos alunos 
enumerados na listagem anexa, para o ano letivo 2024/2025. 

 Barcelos, 26 de março de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

**Excerto 4.** [Ata n.º 7 | reunião ordinária | 2025-03-31]
PROPOSTA N.º 35. Aprovação da Ata em Minuta. 
 Propõe-se, nos termos do n.º 3, do artigo 57.º, do Anexo I, da Lei n.º 75/2013, 
de 12 de setembro, a aprovação da presente ata em minuta. 
 Deliberado, por unanimidade, aprovar. 

 E nada mais havendo a tratar, o Senhor Presidente declarou encerrada a 
reunião quando eram dezasseis horas e quinze minutos, da qual para constar e por estar 
conforme se lavrou a presente ata que vai ser assinada pelo Senhor Presidente e por quem 
a secretariou. 
 ASSINATURAS 

O PRESIDENTE DA CÂMARA, 

(Mário Constantino Araújo Leite da Silva Lopes, Dr.)

SECRETARIARAM 

(Clara Alexandra Miranda Pereira, Dra.) 

 (Maria da Conceição Araújo Silva Pinheiro, Dra.)

**Excerto 5.** [Ata n.º 7 | reunião ordinária | 2025-03-31]
deliberativo do município sob proposta do seu órgão executivo, para que posteriormente possa ser remetido 
à autoridade Tributária (Repartição de Finanças). 
 Em face do exposto, propomos, que a Exma. Câmara Municipal delibere: 
 a) Aprovar a presente proposta nos termos do previsto na alínea ccc) do n.º1, 
do artigo 33.º, do anexo I, da Lei n.º75/2013, de 12 de setembro; 
 b) Submeter a presente proposta à apreciação e votação da Assembleia Municipal, nos termos do previsto da alínea e), do n.º1, do artigo 25.º, do Anexo I, da Lei 
n.º75/2013, de 12 de setembro e no previsto no n.º6 do artigo 45.º do Estatuto dos Benefícios Fiscais, aprovado pelo DL n.º215/89, de 1 de julho, na sua redação atualizada. 
 Barcelos, 26 de março de 2025. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, aprovar a presente proposta.

</details>

---

## C42

**Pergunta:** Em que reunião foi aprovada pela primeira vez a contratação do empréstimo bancário de médio e longo prazo, até ao limite de 25.000.000 €, para financiar diversos investimentos do PPI?

**Resposta de referência:** Foi aprovada pela primeira vez na reunião ordinária de 17 de fevereiro de 2025 (ata n.º 4, proposta n.º 12), por maioria, com a abstenção dos vereadores do Partido Socialista. A Assembleia Municipal aprovou-a depois, a 24 de fevereiro de 2025.

**Resposta a avaliar:**

> A primeira aprovação da contratação do empréstimo bancário de médio e longo prazo, até ao limite de 25.000.000€, ocorreu na reunião de 24 de fevereiro de 2025, conforme mencionado no Excerto 4.
> 
> (Ata n.º 4, 2025-02-17)

<details><summary>Excertos recuperados (10)</summary>

**Excerto 1.** [Ata n.º 9 | reunião extraordinária | **2025**-04-22]
PROPOSTA N.º 3. Contratação de empréstimo bancário de médio e longo 
prazo, até ao limite de **25.000.000**€ para financiamento de diversos investimentos do 
PPI. 
 Na sequência da aprovação da

**Excerto 2.** [Ata n.º 12 | reunião ordinária | **2025**-05-26]
PROPOSTA N.º **24**. Aprovação da Minuta de Contrato para a Contratação 
de empréstimo bancário de médio e longo prazo, até ao limite de **25.000.000**€ para financiamento de diversos investimentos do PPI. 
 Sob proposta do Órgão Executivo, aprovada em reunião de 17.02.**2025**, foi submetida à Assembleia Municipal um pedido de autorização para a contratação de um empréstimo bancário, até ao limite de **25.000.000**€, para financiar um conjunto de investimentos enumerados na referida proposta. 
 O Órgão Deliberativo deliberou favoravelmente a proposta apresentada, em 
sessão de **24**.02.**2025**, conforme certidão que faz parte do processo. 
 Na sequência da análise das diversas propostas, o júri formulou um projeto de 
decisão, no sentido de adjudicar o financiamento à proposta apresentada pelo Crédito 
Agrícola, na modalidade de taxa variável, com um spread de 0.18%, o qual mereceu a 
concordância dos Órgãos Executivo e Deliberativo, em 22.04.**2025** e 29.04.**2025**, respetivamente. 
 Comunicada a deliberação de adjudicação, estamos na fase de aprovação da 
minuta do contrato, que foi objeto de apreciação prévia e considerada em condições de 
ser aceite. 
 Nestes termos, propõe-se a aprovação da minuta de contrato, em anexo, que 
se dá aqui por reproduzida para todos os efeitos legais, para posteriormente ser assinado 
o contrato a submeter a visto do Tribunal de Contas. 
 Barcelos, 21 de maio de **2025**.

**Excerto 3.** [Ata n.º 19 | reunião ordinária | **2025**-09-15]
euros) para efeito de visto prévio, exige 

que os investimentos a financiar com aquela operação constem no PPI com o valor estimada para a sua execução, ficando a fonte de financiamento a determinar. 
 Nesta alteração foram também inscritas duas obras objeto de candidaturas: -- 
 “Reabilitação da Igreja Matriz”, com o valor de 1.252.050€ (um milhão duzentos e cinquenta e dois mil e cinquenta euros) que faz parte da candidatura já aprovada, 
denominada “Barcelos Medieval nos Caminhos de Santiago”; 
 Construção da Bancada no Campo de Treinos Sintético do lado Nascente, com 
o valor 400.500€ (quatrocentos mil e quinhentos euros). 
 Por último houve necessidade de introduzir valores para garantir despesa de 
Transportes Públicos para os próximos 2 (dois) anos, 2026 e 2027, no valor total de 
10.388.000€ (dez milhões trezentos e oitenta e oito mil euros). 
 A presente alteração modificativa está traduzida nos documentos em anexo, 
que fazem parte integrante desta proposta. 
 Considerando que, na reunião do passado dia 8 do corrente mês, foi aprovada 
a

**Excerto 4.** [Ata n.º 4 | reunião ordinária | **2025**-02-17]
ovas propostas. 
 Outras condições: A Câmara reserva-se o direito de não proceder à contratação do empréstimo, caso não considere interessantes as condições que venham a ser apresentadas pelos bancos. 
 Prazo para apresentação de propostas: o prazo para a apresentação das propostas não deverá ser inferior a 10 dias uteis. 
 Modo de apresentação das propostas: as propostas devem ser entregues diretamente no Departamento Financeiro, a funcionar no Edifício dos Paços Concelho, durante o horário de expediente, em sobrescrito fechado, com a indicação no exterior 
“PROSPOSTA PARA A CONTRATAÇÃO DE EMPRÉSTIMO MÉDIO E LONGO 
PRAZO ATÉ AO MONTANTE DE **25.000.000**€” ou enviadas para o endereço eletrónico 
fernandaareia@cm-barcelos.pt 
 Considerando que o montante do empréstimo a contratar é superior a 10% do 
Plano Plurianual de Investimentos, nos termos do n.º 2, do artigo 51, da Lei n.º 73/2013, 
de 3 de setembro na sua redação atual, a autorização para contratação do empréstimo é 
da competência da Assembleia Municipal. 

 Conjugado o referido no parágrafo anterior com as disposições da Lei nº 
75/2013, de 12 de setembro, designadamente alínea ccc), do nº 1, do artigo 33 e alínea f), 
do nº 1, do artigo 25ª, propõe-se que a Câmara Municipal solicitar à Assembleia Municipal autorização iniciar o procedimento de contratação do empréstimo nas condições 
acima apresentadas. 
 Barcelos, 12 de fevereiro de **2025**.

**Excerto 5.** [Ata n.º 19 | reunião ordinária | **2025**-09-15]
PROPOSTA N.º 2. 5ª Alteração Modificativa ao Orçamento e Grandes Opções do Plano 
 O Orçamento e as Grandes Opções do Plano são documentos previsionais dinâmicos, pelo que ao longo do exercício vão sendo ajustados, em razão das circunstâncias 
supervenientes resultantes da execução, bem como do conhecimento mais aprofundado 
dos projetos e/ou investimentos. 
 As alterações orçamentais, modificativas e permutativas, estão previstas no 
normativo que estabelece a disciplina contabilística, o Dec-Lei nº 192/2015, de 11 de setembro, especificamente na norma NCP 26 – Contabilidade e Relato. 
 A presente alteração modificativa tem por objetivo ajustar o valor das dotações 
de projetos/investimentos que se encontram inscritos no Plano Plurianual de Investimentos (PPI), quer no que respeita a valores, encargos plurianuais e fontes de financiamento. 
 Mencionar que o Tribunal de Contas, que está a apreciar empréstimo “contratado” até **25.000.000**€ (vinte e cinco milhões de euros) para efeito de visto prévio, exige 

que os investimentos a financiar com aquela operação constem no PPI com o valor estimada para a sua execução, ficando a fonte de financiamento a determinar.

**Excerto 6.** [Ata n.º 4 | reunião ordinária | **2025**-02-17]
financeiras nas contas de 2023 no montante dos 18 Milhões de euros. Este acordo que, diga-se 
em boa verdade, permitiu que o Município tivesse saído do “garrote” financeiro hipotecado durante 12 anos. 
 Para o cumprimento do acordo, os órgãos do Município aprovaram a contração de um empréstimo de médio/longo prazo no valor de 25 Milhões de euros, para não 
prejudicar outros investimentos em curso e, ainda, porque a boa situação financeira do 
Município que tinha e continua a ter permite-lhe uma margem de endividamento assinalável e, por isso, recorrer a este mecanismo de financiamento. 
 Aqui chegados, é importante dizermos que todos os compromissos assumidos 
por este executivo, são para cumprir e os passos indispensáveis para a persecução dos 
investimentos já inscritos nos documentos previsionais de contas numa lógica de encargos plurianuais com investimentos jamais alcançados neste concelho, é necessário um 
planeamento muito apurado para os múltiplos investimentos e proveniência dos seus 
montantes. 
 Nesse sentido, e como podemos observar, no PPI dos documentos previsionais 
de contas de **2025** e seguintes, há projetos com financiamentos de Fundos Comunitários 
(PRR e Portugal 2030) e outros com financiamentos próprios municipais.

**Excerto 7.** [Ata n.º 4 | reunião ordinária | **2025**-02-17]
servar, no PPI dos documentos previsionais 
de contas de **2025** e seguintes, há projetos com financiamentos de Fundos Comunitários 
(PRR e Portugal 2030) e outros com financiamentos próprios municipais. 
 Em documento anexo, que se dá aqui por reproduzido, está calculada a capacidade de endividamento do Município para **2025**, de acordo com a qual, depois de refletida toda a dívida relevante do grupo autárquico, se situa nos 37.728.039€, pelo que a 
contratação proposta utilizará 66.26% da capacidade anual. 
 Para o efeito, propõe-se a abertura de um procedimento de consulta ao mercado que tenha por base as seguintes condições técnicas: 
 Natureza do empréstimo: Empréstimo de médio e longo prazo; 
 Finalidade: Diversos investimentos, os quais se enumeram: 

 Centro Operacional de Barcelos - COB - 5.300.000€ (cinco milhões e trezentos 
mil euros) 
 Variante Urbana Poente – Centro Hospitalar de Barcelos - 4.722.698€ (quatro 
milhões setecentos e vinte e dois mil, seiscentos e noventa e oito euros) 
 Variante Urbana Nascente - 2.756.000€ (dois milhões setecentos e cinquenta e 
seis mil euros) 
 Acordo Quadro – Recuperação da Rede Viária Municipal - 4.240.000€ (quatro 
milhões, duzentos e quarenta mil euros) 
 Projeto da Nova Ponte Urbana - 3.075.000€ (três milhões e setenta e cinco mil 
euros) 
 Construção de Piscina Municipal - Galegos de Stª Maria - 4.452.000€ (quatro 
milhões quatrocentos e cinquenta e dois mil euros) 
 Construção de Piscina Municipal – Viatodos - 4.028.000€ (quat

**Excerto 8.** [Ata n.º 17 | reunião ordinária | **2025**-08-04]
PROPOSTA N.º 68. Procedimento para a contratação de um empréstimo de 
médio e longo prazo, até ao montante máximo de 25.000,000 €, destinado a financiar 
diversos investimentos. Para conhecimento. [Registo n.º 37338/**2025**]. 

 No âmbito do procedimento supra identificado, foi apresentada pela Caixa 
Geral de Depósitos uma «Pronúncia – Audiência Prévia». 
 A citada pronúncia, foi objeto de apreciação pelo júri do procedimento que 
reiterou a aceitação da proposta apresentada pela Caixa de Crédito Agrícola Mútuo, posição que mereceu a concordância do Senhor Presidente, Dr. Mário Constantino Lopes, 
mediante Despacho exarado parar o efeito, a 22 de julho de **2025**. 
 Atenta a factualidade/matéria em apreço, impõe-se que da mesma seja dado 
conhecimento aos órgãos do Município de Barcelos. 
 Assim, em face do exposto e no uso das competências legalmente cometidas 
às autarquias locais, proponho que Exma. Câmara Municipal de Barcelos delibere tomar 
conhecimento e submeter à Assembleia Municipal para os mesmos efeitos. 
 Barcelos, 30 de julho de **2025**. 
 O PRESIDENTE DA CÂMARA, 
 (Mário Constantino Lopes, Dr.) 
 Deliberado, por unanimidade, tomar conhecimento dos documentos referidos na presente proposta e remeter à Assembleia Municipal para o mesmo efeito.

**Excerto 9.** [Ata n.º 13 | reunião ordinária | **2025**-06-16]
PROPOSTA N.º 2. 4ª Alteração Modificativa ao Orçamento e Grandes Opções do Plano. 
 O Orçamento e as Grandes Opções do Plano são documentos previsionais dinâmicos, pelo que ao longo do exercício vão sendo ajustados, em razão das circunstâncias 
supervenientes que vão surgindo no plano da execução ou do conhecimento mais aprofundado dos projetos e/ou investimentos. 
 As alterações orçamentais, modificativas e permutativas, estão previstas no 
normativo que estabelece a disciplina contabilística, o Dec-Lei nº 192/2015, de 11 de setembro, especificamente na norma NCP 26 – Contabilidade e Relato. 
 A presente alteração modificativa tem por objetivo ajustar as dotações de projetos que se encontram inscritos no Plano Plurianual de Investimentos (PPI) aos montantes que se perspetivam na presente data, designadamente: 
 •face à informação transmitida pelo mercado; 
 •do cronograma financeiro resultante dos procedimentos contratuais; 
 •da estimativa decorrente do projeto de execução. 
 Consideramos oportuno assinalar no PPI, na coluna relativa às fontes de financiamento, que a construção do Pavilhão Multiusos é uma obra financiada até ao limite 
de 85%, pelo ITI – Investimentos Territoriais Integrados, CIM Cávado, cuja receita no 
valor de 2.550.000€ (dois milhões e quinhentos e cinquenta mil euros) já consta do orçamento, mas não foi assinalada na respetiva coluna.

**Excerto 10.** [Ata n.º 4 | reunião ordinária | **2025**-02-17]
euros) 
 Construção de Piscina Municipal - Galegos de Stª Maria - 4.452.000€ (quatro 
milhões quatrocentos e cinquenta e dois mil euros) 
 Construção de Piscina Municipal – Viatodos - 4.028.000€ (quatro milhões e 
vinte e oito mil euros) 
 O financiamento de cada investimento terá como limite o valor de adjudicação 
no procedimento concursal. 
 Montante: até ao montante máximo de **25.000.000**€; 
 Prazo: até 20 anos após a data de perfeição do contrato; 
 Período de utilização: até 3 anos após a data de perfeição do contrato; 
 Período de carência: 2 anos após a data da perfeição do contrato; 
 Taxa de Juro: As entidades bancárias poderão apresentar, duas modalidades 
de contratar: 
 Taxa de Juro Fixa, correspondente ao indexante acrescida de spread, aplicável 
durante todo o período de vida do contrato. Para efeitos de comparabilidade, deverão 
indicar a fixação da taxa no dia 30 de janeiro de **2025**. 
 Taxa de Juro Variável, correspondendo á taxa Euribor a seis meses do início 
do período da contagem de juros, com floor zero, acrescida de spred, e que vigorará, 
durante todo o período de vida do contrato. 
 Os concorrentes podem apresentar proposta para uma ou duas modalidades 
a contratar.

</details>

---
