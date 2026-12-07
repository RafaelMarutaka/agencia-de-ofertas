// Rode no javascript_tool (com await) na aba do chatgpt.com, depois que TODAS as imagens terminarem.
// Baixa as imagens geradas da conversa, em ordem, com os nomes da lista (vão pra Downloads do PC).
// Se o ChatGPT gerou 2 versões de alguma imagem, passe em "pular" a posição (1 = primeira imagem
// única da conversa) das versões descartadas. Retorna o que baixou e quantas imagens achou.
await (async (nomes, pular = []) => {
  const unicas = [...new Set([...document.querySelectorAll("main img")]
    .filter((i) => /^blob:|estuary|oaiusercontent/.test(i.src) && i.naturalWidth >= 512)
    .map((i) => i.src))].filter((_, n) => !pular.includes(n + 1));
  const feitos = [];
  for (let n = 0; n < Math.min(nomes.length, unicas.length); n++) {
    const b = await (await fetch(unicas[n], { credentials: "include" })).blob();
    const a = document.createElement("a");
    a.href = URL.createObjectURL(b);
    a.download = nomes[n];
    document.body.appendChild(a);
    a.click();
    a.remove();
    feitos.push([nomes[n], b.type, b.size]);
    await new Promise((r) => setTimeout(r, 700)); // o navegador não junta os downloads
  }
  return { achadas: unicas.length, baixadas: feitos };
})(["SLUG-mockup.png", "SLUG-ficha-01.png", "SLUG-ficha-02.png"], []);
