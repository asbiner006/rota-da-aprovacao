# Rota da Aprovação

**Acesse:** https://asbiner006.github.io/rota-da-aprovacao/

Plataforma de estudo gratuita para **concursos públicos, ENEM e cursos de Pacote Office**, em todo o Brasil. Só indica conteúdo grátis disponível na internet. A pessoa escolhe o concurso, informa quanto tempo livre tem em cada dia e recebe a semana de estudos pronta, com revisões programadas e controle de questões e simulados.

## Funcionalidades

- **Aulas no próprio site:** 259 aulas escritas (150 de concurso, incluindo Direito Previdenciário, Penal, Processo Penal, Trânsito, Lei 8.112, Ética, Legislação Especial, Direitos Humanos, Conhecimentos Bancários e Matemática Financeira; 85 do ENEM; 24 de Excel, Word e PowerPoint), com resumo, exemplo, pegadinha, questões e vídeos. Cada matéria é uma pasta com o que falta estudar, o que já foi estudado, videoaulas e links oficiais (lei seca no Planalto) para os conteúdos ainda sem aula.
- **Cursos grátis de Pacote Office:** Excel do zero, Excel intermediário, Word e PowerPoint, com módulos, videoaulas grátis por tópico, teste com correção e plano de estudo.
- **Arquivos para praticar** (pasta `exercicios/`): 4 planilhas de Excel com instruções, exercício e gabarito, além de exercícios de Word e PowerPoint. Para gerar de novo: `python3 ferramentas/gen_exercicios.py`.
- **Página do ENEM:** as 4 áreas e a redação, com provas oficiais do Inep, matriz de referência e o app MEC Enem.
- **Cole seu edital:** cole o conteúdo programático de qualquer edital e o site separa as matérias e os tópicos e monta o plano.
- **Todo o Brasil:** escolha o estado e veja concursos típicos (PM, Polícia Civil, TJ, prefeituras e professor da rede estadual) dos 27 estados.
- **ENEM:** as 4 áreas e a redação, com tópicos, dicas de TRI e simulados.
- **Plano que perdoa:** botão Atrasei reorganiza a semana sem acumular; Semana difícil deixa só o essencial.
- **Onde ganhar pontos:** cruza o peso de cada matéria com o seu acerto e mostra onde vale mais a pena melhorar, com nota de corte.
- **Modo ônibus:** flashcards com revisão espaçada, leitura em voz alta dos tópicos e revisões rápidas.
- **Professor virtual com ilustrações ao vivo:** responde dúvidas (modo grátis com as aulas do site, ou IA grátis com a chave do Gemini do aluno) e mostra o assunto na prática: planilha de Excel de verdade, com fórmulas digitadas passo a passo e recálculo na hora quando o aluno muda os valores, além de contas passo a passo, tabelas, gráficos, linhas do tempo e fluxos.
- **Aula no formato tema:** cada aula abre organizada como um tema de faculdade EAD: introdução com objetivos, módulos (conceitos, aprofundamento, prática), "Vem que eu te explico" com vídeo, "Verificando o aprendizado" ao fim de cada módulo, considerações finais com quadro-resumo e Explore +. Índice dos módulos ao lado (no celular, no topo) e progresso do tema.
- **Aula em cartões:** cada aula vira uma sequência de cartões (uma ideia por tela), com barra de progresso, perguntas rápidas no meio, exemplo resolvido, planilha ao vivo, pegadinha, quadro-resumo e próxima aula no fim. Dá para passar arrastando o dedo e trocar para a aula em página única.
- **Sala de aula com exemplos no quadro:** em todas as aulas, o Prof. Ari mostra um exemplo resolvido (situação, regra e conclusão), um quadro-resumo e, quando existe, a planilha ou o esquema montado passo a passo enquanto ele fala. Com IA ligada, ele cria uma ilustração nova para as aulas que ainda não têm.
- **Sala de estudo ao vivo:** quem cria a sala manda o link ou o código; o grupo conversa, pergunta ao professor (todos veem a resposta e as ilustrações) e faz quiz com placar. Conexão direta entre os aparelhos (WebRTC), sem cadastro e sem guardar mensagens.
- **Grupo de estudo:** ranking da semana com amigos por link, sem cadastro.
- **Concursos com matérias prontas** (com base nos últimos editais): INSS, Banco do Brasil, Receita Federal, PRF, IBGE, Caixa e TRTs, além de concursos do Ceará: Polícia Civil, Polícia Militar, TJ-CE, Guarda Municipal de Fortaleza e prefeituras. Também tem uma base comum para quem ainda não tem edital e um concurso personalizado.
- **Mapa de estudo para qualquer rotina:** modelos para 30 min por dia, 1 hora por dia, escala/plantão, só fim de semana, rotina imprevisível e tempo integral, com o caminho até a prova e aplicação ao plano em um clique.
- **Página de cada concurso:** o que estudar primeiro, a ordem sugerida em fases, como a banca cobra e onde treinar.
- **Montar meu plano, passo a passo:** escolher o concurso, dizer o quanto sabe de cada matéria, encaixar o tempo de cada dia e ajustar a semana bloco por bloco.
- **Plano semanal automático:** distribui os blocos de estudo conforme o peso de cada matéria e o seu nível de conhecimento.
- **Cronômetro de estudo (Pomodoro):** botão ▶ Estudar em cada bloco, com 25 min de foco e 5 de pausa, aviso sonoro e conclusão automática do bloco. Também tem um cronômetro livre.
- **Sequência e resumo da semana:** dias seguidos estudando, recorde, horas estudadas contra as planejadas e minutos por dia.
- **Edital em tópicos:** cada matéria com a lista de assuntos mais cobrados para marcar, com porcentagem do edital estudado e espaço para adicionar tópicos.
- **Videoaulas grátis:** links de vídeos por matéria e por tópico, também no cronômetro e na página de cada concurso.
- **Sugestão de simulados no plano:** ritmo de simulados conforme a data da prova e links grátis para o concurso escolhido.
- **Revisões espaçadas:** cada bloco concluído agenda revisões em 1, 7 e 30 dias.
- **Questões e simulados:** registro de acertos por matéria e evolução nas notas dos simulados.
- **Busca de simulados grátis:** monta as buscas nos principais sites de simulados e provas anteriores.
- **Backup:** gera um código para levar o plano para outro aparelho.

## Como usar

É um site estático de um arquivo só (`index.html`). Não precisa de servidor nem de instalação: basta abrir o arquivo no navegador ou publicá-lo no GitHub Pages, no Netlify ou no Cloudflare Pages.

Os dados de cada pessoa ficam salvos no navegador dela (`localStorage`). Nada é enviado para servidores.

## Aviso

Projeto independente, sem vínculo com bancas ou órgãos públicos. As matérias e os pesos são uma referência baseada em editais anteriores; sempre confira o edital oficial do seu concurso.

## Autor

Criado por **Abner Campos** — [LinkedIn](https://www.linkedin.com/in/abner-campos-1310b02a5)

## Licença

[MIT](LICENSE)
