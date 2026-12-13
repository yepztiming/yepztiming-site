/* YepzTiming 多语言界面切换：英文(默认)/西语/葡语。用户选择保存在 localStorage。 */
(function () {
  "use strict";
  var KEY = "yepztiming_lang";

  // 产品型号、OE号、品牌名保持原样，不翻译（这些是国际通用标识）。
  var ES = {
    // 导航与通用
    "Home": "Inicio", "Products": "Productos", "OE / Fitment": "OE / Aplicación",
    "About Us": "Sobre nosotros",
    "Factory": "Fábrica", "Quality": "Calidad", "FAQ": "Preguntas frecuentes",
    "Contact Us": "Contáctenos", "Get a quote": "Solicitar cotización",
    "Request a quote": "Solicitar cotización", "Request a quotation": "Solicitar una cotización",
    "Skip to content": "Ir al contenido", "Menu": "Menú", "Contact": "Contacto",
    "Email:": "Correo:", "Email": "Correo electrónico", "WhatsApp": "WhatsApp",
    "WhatsApp available": "WhatsApp disponible",

    // 分类与产品
    "Timing Chain Kits": "Kits de cadena de distribución", "Timing Belt Kits": "Kits de correa de distribución",
    "Timing chain kits": "Kits de cadena de distribución", "Timing belt kits": "Kits de correa de distribución",
    "Belt Tensioners": "Tensores de correa", "Belt tensioners": "Tensores de correa", "Belt Tensioner": "Tensor de correa",
    "Idler Pulleys": "Poleas locas", "Idler pulleys": "Poleas locas",
    "Timing Pulleys": "Poleas de distribución", "Timing pulleys": "Poleas de distribución",
    "All Products": "Todos los productos", "All products": "Todos los productos",
    "Chain kits": "Kits de cadena", "Belt kits": "Kits de correa", "Components": "Componentes",
    "Tensioners & idlers": "Tensores y poleas locas", "Pulleys & sprockets": "Poleas y piñones",
    "Kit components": "Componentes del kit", "Vehicle applications": "Aplicaciones del vehículo",
    "Vehicle application": "Aplicación del vehículo", "Related products": "Productos relacionados",
    "View details →": "Ver detalles →", "See OE reference": "Ver referencia OE",
    "OE reference:": "Referencia OE:", "OE reference": "Referencia OE",
    "OE cross reference": "Referencia cruzada OE", "By OE number": "Por número OE",
    "Brand application": "Aplicación por marca",

    // 首页
    "Your trusted": "Su fabricante de confianza", "timing system": "sistema de distribución",
    " manufacturer worldwide": " manufacture para todo el mundo",
    "YepzTiming is a timing system factory manufacturing chain kits, belt kits, tensioners, pulleys and idlers. Our catalogue covers 100+ part numbers with 400+ OE references, 1,100+ cross-references and vehicle fitment data for Asian, European and American models. Factory-direct supply with fast OE-number sourcing.": "YepzTiming es una fábrica de sistemas de distribución que fabrica kits de cadena, kits de correa, tensores, poleas y poleas locas. Nuestro catálogo cubre más de 100 referencias con más de 400 números OE, más de 1.100 referencias cruzadas y datos de aplicación para vehículos asiáticos, europeos y americanos. Suministro directo de fábrica con búsqueda rápida por número OE.",
    "Explore products": "Explorar productos",
    "Precision timing solutions, factory direct": "Soluciones de distribución de precisión, directo de fábrica",
    "From timing chain kits to belt kits, tensioners, pulleys and idlers - YepzTiming provides complete timing solutions with consistent quality and fast sourcing by OE number.": "De kits de cadena a kits de correa, tensores, poleas y poleas locas, YepzTiming ofrece soluciones completas de distribución con calidad constante y búsqueda rápida por número OE.",
    "Factory direct": "Directo de fábrica", "No trading middleman": "Sin intermediarios comerciales",
    "Global supply": "Suministro global", "Worldwide customers": "Clientes en todo el mundo",
    "references": "referencias", "Kits, tensioners & pulleys": "Kits, tensores y poleas",
    "OE matching": "Correspondencia OE", "Source by part number": "Buscar por número de pieza",
    "Product range": "Gama de productos",
    "Complete timing system solutions": "Soluciones completas para el sistema de distribución",
    "Complete chain kits with guides, sprockets, tensioner and hardware.": "Kits de cadena completos con guías, piñones, tensor y herrajes.",
    "Belt, tensioner and idlers matched as a complete service set.": "Correa, tensor y poleas locas combinados como un juego de servicio completo.",
    "Hydraulic, mechanical tensioners and sealed-bearing idler pulleys.": "Tensores hidráulicos y mecánicos, y poleas locas con rodamiento sellado.",
    "Crankshaft and camshaft sprockets with precise tooth geometry.": "Piñones de cigüeñal y árbol de levas con geometría dental precisa.",
    "Hot selling": "Más vendidos", "Popular timing kits for the automotive aftermarket": "Kits de distribución populares para el mercado de repuestos automotriz",
    "All timing kits": "Todos los kits de distribución", "View range →": "Ver gama →",

    // 产品中心/筛选
    "Brand": "Marca", "Applications": "Aplicaciones", "brands": "marcas",
    "Asian, European & American vehicles": "Vehículos asiáticos, europeos y americanos",
    "Make": "Marca", "Model": "Modelo", "Engine": "Motor", "Year": "Año", "Years": "Años",
    "Part type": "Tipo de pieza", "Vehicle": "Vehículo", "Multiple": "Múltiple", "Supply": "Suministro",
    "MOQ & lead time": "MOQ y plazo de entrega", "MOQ, samples & lead time": "MOQ, muestras y plazo de entrega",
    "Aftermarket parts. OEM names used for fitment reference only.": "Piezas de repuesto. Los nombres OEM se usan solo como referencia de aplicación.",
    "Sample image - replace": "Imagen de muestra - reemplazar",
    "Sample image - replace before launch": "Imagen de muestra - reemplazar antes del lanzamiento",
    "Sample image - replace with your own product photo before launch.": "Imagen de muestra: reemplace con su propia foto de producto antes del lanzamiento.",
    "Need this part or a cross reference?": "¿Necesita esta pieza o una referencia cruzada?",
    "Send the OE number and quantity for a fast quotation.": "Envíe el número OE y la cantidad para una cotización rápida.",
    "Need this kit or a cross reference?": "¿Necesita este kit o una referencia cruzada?",
    "Send the OE number and estimated quantity for a fast quotation.": "Envíe el número OE y la cantidad estimada para una cotización rápida.",
    "More Belt Tensioners": "Más tensores de correa", "More Idler Pulleys": "Más poleas locas",

    // 工厂/质量
    "A factory focused on the timing system": "Una fábrica enfocada en el sistema de distribución",
    "What we do": "Qué hacemos", "Focused range, controlled process": "Gama enfocada, proceso controlado",
    "Application data": "Datos de aplicación",
    "Parts are matched to vehicle applications and OE references before they are offered.": "Las piezas se adaptan a las aplicaciones del vehículo y a las referencias OE antes de ofrecerse.",
    "Production and assembly": "Producción y ensamblaje",
    "Components are produced and kits assembled to the confirmed specification.": "Los componentes se producen y los kits se ensamblan según la especificación confirmada.",
    "Inspection": "Inspección",
    "Dimensional, bearing and visual checks are carried out before packing.": "Se realizan verificaciones dimensionales, de rodamiento y visuales antes del embalaje.",
    "Export": "Exportación", "Documents and packing are prepared for customers worldwide.": "Los documentos y el embalaje se preparan para clientes de todo el mundo.",
    "Factory profile": "Perfil de fábrica",
    "Buyers value proof. Add real workshop images with descriptive alt text, for example:": "Los compradores valoran las pruebas. Agregue fotos reales del taller con texto alternativo descriptivo, por ejemplo:",
    "Working with us": "Trabajar con nosotros", "OEM and ODM support": "Soporte OEM y ODM", "Talk to our team": "Hable con nuestro equipo",
    "Quality control": "Control de calidad", "Quality checks before a part leaves the factory": "Controles de calidad antes de que una pieza salga de fábrica",
    "Incoming material": "Material entrante", "In-process checks": "Controles en proceso",
    "Dimensions, tooth profile and assembly alignment are sampled during production.": "Durante la producción se muestrean dimensiones, perfil dental y alineación del ensamblaje.",
    "Final inspection": "Inspección final",
    "Finished parts and kits are visually inspected and packed with the correct hardware.": "Las piezas y kits terminados se inspeccionan visualmente y se empaquetan con los herrajes correctos.",
    "Certifications": "Certificaciones", "Documents available on request": "Documentos disponibles a solicitud",
    "Request documents": "Solicitar documentos",

    // OE/适配
    "Find the right timing part by vehicle or OE number": "Encuentre la pieza de distribución correcta por vehículo o número OE",
    "Method 1": "Método 1", "Method 2": "Método 2",
    "Search by OE or interchange number": "Buscar por número OE o de intercambio",
    "Search by vehicle application": "Buscar por aplicación del vehículo", "Available as": "Disponible como",
    "Our reference": "Nuestra referencia", "Timing belt kit": "Kit de correa de distribución",
    "Timing component": "Componente de distribución", "Ford application": "Aplicación Ford",
    "Kit, tensioner, idler": "Kit, tensor, polea loca", "Kit, belt, tensioner": "Kit, correa, tensor",
    "Kit, pulley, idler": "Kit, polea, polea loca",

    // FAQ
    "Frequently asked questions": "Preguntas frecuentes",
    "What is your minimum order quantity (MOQ)?": "¿Cuál es su cantidad mínima de pedido (MOQ)?",
    "Can I get a sample before placing an order?": "¿Puedo obtener una muestra antes de realizar un pedido?",
    "Send the OE number and quantity so we can prepare the correct sample.": "Envíe el número OE y la cantidad para que podamos preparar la muestra correcta.",
    "What is the lead time?": "¿Cuál es el plazo de entrega?",
    "Lead time depends on the part number and order quantity.": "El plazo de entrega depende del número de pieza y de la cantidad del pedido.",
    "Do you support private label packaging?": "¿Admiten embalaje con marca propia?",
    "How do I confirm that a part fits my vehicle?": "¿Cómo confirmo que una pieza se adapta a mi vehículo?",
    "fitment guide": "guía de aplicación", "Which markets do you supply?": "¿A qué mercados abastecen?",
    "Are your parts original equipment?": "¿Sus piezas son equipo original?", "Still need an answer?": "¿Necesita más información?",
    "Send a short RFQ": "Enviar una consulta breve", "Contact our sales team": "Contacte a nuestro equipo de ventas",

    // 联系表单
    "RFQ form": "Formulario de consulta", "Your name *": "Su nombre *", "Email *": "Correo electrónico *",
    "Company": "Empresa", "Country": "País", "Vehicle, engine and year": "Vehículo, motor y año",
    "Estimated quantity": "Cantidad estimada", "Enquiry type": "Tipo de consulta", "Quotation": "Cotización",
    "Sample request": "Solicitud de muestra", "Fitment confirmation": "Confirmación de aplicación", "Other": "Otro",
    "Message": "Mensaje", "Replace": "Reemplazar", "YOUR_FORM_ID": "ID_DEL_FORMULARIO",
    "Send enquiry": "Enviar consulta", "Prefer to talk now?": "¿Prefiere hablar ahora?",
    "Chat on WhatsApp": "Chatear por WhatsApp", "What to include": "Qué incluir",
    "Sourcing": "Abastecimiento", "Our factory": "Nuestra fábrica"
  };

  var PT = {
    // 导航与通用
    "Home": "Início", "Products": "Produtos", "OE / Fitment": "OE / Aplicação",
    "About Us": "Sobre nós",
    "Factory": "Fábrica", "Quality": "Qualidade", "FAQ": "Perguntas frequentes",
    "Contact Us": "Fale conosco", "Get a quote": "Solicitar orçamento",
    "Request a quote": "Solicitar orçamento", "Request a quotation": "Solicitar um orçamento",
    "Skip to content": "Ir para o conteúdo", "Menu": "Menu", "Contact": "Contato",
    "Email:": "E-mail:", "Email": "E-mail", "WhatsApp": "WhatsApp",
    "WhatsApp available": "WhatsApp disponível",

    // 分类与产品
    "Timing Chain Kits": "Kits de corrente de distribuição", "Timing Belt Kits": "Kits de correia de distribuição",
    "Timing chain kits": "Kits de corrente de distribuição", "Timing belt kits": "Kits de correia de distribuição",
    "Belt Tensioners": "Tensores de correia", "Belt tensioners": "Tensores de correia", "Belt Tensioner": "Tensor de correia",
    "Idler Pulleys": "Polias intermediárias", "Idler pulleys": "Polias intermediárias",
    "Timing Pulleys": "Polias de distribuição", "Timing pulleys": "Polias de distribuição",
    "All Products": "Todos os produtos", "All products": "Todos os produtos",
    "Chain kits": "Kits de corrente", "Belt kits": "Kits de correia", "Components": "Componentes",
    "Tensioners & idlers": "Tensores e polias intermediárias", "Pulleys & sprockets": "Polias e engrenagens",
    "Kit components": "Componentes do kit", "Vehicle applications": "Aplicações de veículos",
    "Vehicle application": "Aplicação do veículo", "Related products": "Produtos relacionados",
    "View details →": "Ver detalhes →", "See OE reference": "Ver referência OE",
    "OE reference:": "Referência OE:", "OE reference": "Referência OE",
    "OE cross reference": "Referência cruzada OE", "By OE number": "Por número OE",
    "Brand application": "Aplicação por marca",

    // 首页
    "Your trusted": "Seu fabricante de confiança", "timing system": "sistema de distribuição",
    " manufacturer worldwide": " fabricante para todo o mundo",
    "YepzTiming is a timing system factory manufacturing chain kits, belt kits, tensioners, pulleys and idlers. Our catalogue covers 100+ part numbers with 400+ OE references, 1,100+ cross-references and vehicle fitment data for Asian, European and American models. Factory-direct supply with fast OE-number sourcing.": "A YepzTiming é uma fábrica de sistemas de distribuição que fabrica kits de corrente, kits de correia, tensores, polias e polias intermediárias. Nosso catálogo cobre mais de 100 referências com mais de 400 números OE, mais de 1.100 referências cruzadas e dados de aplicação para veículos asiáticos, europeus e americanos. Fornecimento direto da fábrica com busca rápida por número OE.",
    "Explore products": "Explorar produtos",
    "Precision timing solutions, factory direct": "Soluções de distribuição de precisão, direto da fábrica",
    "From timing chain kits to belt kits, tensioners, pulleys and idlers - YepzTiming provides complete timing solutions with consistent quality and fast sourcing by OE number.": "De kits de corrente a kits de correia, tensores, polias e polias intermediárias, a YepzTiming oferece soluções completas de distribuição com qualidade constante e busca rápida por número OE.",
    "Factory direct": "Direto da fábrica", "No trading middleman": "Sem intermediários comerciais",
    "Global supply": "Fornecimento global", "Worldwide customers": "Clientes em todo o mundo",
    "kit references": "referências de kit", "Chain & belt kits": "Kits de corrente e correia",
    "OE matching": "Correspondência OE", "Source by part number": "Buscar por número de peça",
    "Product range": "Linha de produtos",
    "Complete timing system solutions": "Soluções completas para o sistema de distribuição",
    "Complete chain kits with guides, sprockets, tensioner and hardware.": "Kits de corrente completos com guias, engrenagens, tensor e ferragens.",
    "Belt, tensioner and idlers matched as a complete service set.": "Correia, tensor e polias intermediárias combinados como um conjunto completo de serviço.",
    "Hydraulic, mechanical tensioners and sealed-bearing idler pulleys.": "Tensores hidráulicos e mecânicos e polias intermediárias com rolamento selado.",
    "Crankshaft and camshaft sprockets with precise tooth geometry.": "Engrenagens de virabrequim e comando de válvulas com geometria de dentes precisa.",
    "Hot selling": "Mais vendidos", "Popular timing kits for the automotive aftermarket": "Kits de distribuição populares para o mercado de reposição automotiva",
    "All timing kits": "Todos os kits de distribuição", "View range →": "Ver linha →",

    // 产品中心/筛选
    "Brand": "Marca", "Applications": "Aplicações", "brands": "marcas",
    "Asian, European & American vehicles": "Veículos asiáticos, europeus e americanos",
    "Make": "Marca", "Model": "Modelo", "Engine": "Motor", "Year": "Ano", "Years": "Anos",
    "Part type": "Tipo de peça", "Vehicle": "Veículo", "Multiple": "Múltiplo", "Supply": "Fornecimento",
    "MOQ & lead time": "MOQ e prazo de entrega", "MOQ, samples & lead time": "MOQ, amostras e prazo de entrega",
    "Aftermarket parts. OEM names used for fitment reference only.": "Peças de reposição. Os nomes OEM são usados apenas como referência de aplicação.",
    "Sample image - replace": "Imagem de amostra - substituir",
    "Sample image - replace before launch": "Imagem de amostra - substituir antes do lançamento",
    "Sample image - replace with your own product photo before launch.": "Imagem de amostra: substitua pela foto do seu produto antes do lançamento.",
    "Need this part or a cross reference?": "Precisa desta peça ou de uma referência cruzada?",
    "Send the OE number and quantity for a fast quotation.": "Envie o número OE e a quantidade para um orçamento rápido.",
    "Need this kit or a cross reference?": "Precisa deste kit ou de uma referência cruzada?",
    "Send the OE number and estimated quantity for a fast quotation.": "Envie o número OE e a quantidade estimada para um orçamento rápido.",
    "More Belt Tensioners": "Mais tensores de correia", "More Idler Pulleys": "Mais polias intermediárias",

    // 工厂/质量
    "A factory focused on the timing system": "Uma fábrica focada no sistema de distribuição",
    "What we do": "O que fazemos", "Focused range, controlled process": "Linha focada, processo controlado",
    "Application data": "Dados de aplicação",
    "Parts are matched to vehicle applications and OE references before they are offered.": "As peças são compatibilizadas com as aplicações dos veículos e referências OE antes de serem oferecidas.",
    "Production and assembly": "Produção e montagem",
    "Components are produced and kits assembled to the confirmed specification.": "Os componentes são produzidos e os kits montados conforme a especificação confirmada.",
    "Inspection": "Inspeção",
    "Dimensional, bearing and visual checks are carried out before packing.": "Verificações dimensionais, de rolamento e visuais são realizadas antes da embalagem.",
    "Export": "Exportação", "Documents and packing are prepared for customers worldwide.": "Documentos e embalagens são preparados para clientes em todo o mundo.",
    "Factory profile": "Perfil da fábrica",
    "Buyers value proof. Add real workshop images with descriptive alt text, for example:": "Compradores valorizam provas. Adicione fotos reais da fábrica com texto alternativo descritivo, por exemplo:",
    "Working with us": "Trabalhando conosco", "OEM and ODM support": "Suporte OEM e ODM", "Talk to our team": "Fale com nossa equipe",
    "Quality control": "Controle de qualidade", "Quality checks before a part leaves the factory": "Verificações de qualidade antes de uma peça sair da fábrica",
    "Incoming material": "Matéria-prima recebida", "In-process checks": "Verificações em processo",
    "Dimensions, tooth profile and assembly alignment are sampled during production.": "Dimensões, perfil de dentes e alinhamento da montagem são amostrados durante a produção.",
    "Final inspection": "Inspeção final",
    "Finished parts and kits are visually inspected and packed with the correct hardware.": "Peças e kits acabados são inspecionados visualmente e embalados com as ferragens corretas.",
    "Certifications": "Certificações", "Documents available on request": "Documentos disponíveis mediante solicitação",
    "Request documents": "Solicitar documentos",

    // OE/适配
    "Find the right timing part by vehicle or OE number": "Encontre a peça de distribuição certa por veículo ou número OE",
    "Method 1": "Método 1", "Method 2": "Método 2",
    "Search by OE or interchange number": "Buscar por número OE ou de intercâmbio",
    "Search by vehicle application": "Buscar por aplicação do veículo", "Available as": "Disponível como",
    "Our reference": "Nossa referência", "Timing belt kit": "Kit de correia de distribuição",
    "Timing component": "Componente de distribuição", "Ford application": "Aplicação Ford",
    "Kit, tensioner, idler": "Kit, tensor, polia intermediária", "Kit, belt, tensioner": "Kit, correia, tensor",
    "Kit, pulley, idler": "Kit, polia, polia intermediária",

    // FAQ
    "Frequently asked questions": "Perguntas frequentes",
    "What is your minimum order quantity (MOQ)?": "Qual é a quantidade mínima de pedido (MOQ)?",
    "Can I get a sample before placing an order?": "Posso obter uma amostra antes de fazer um pedido?",
    "Send the OE number and quantity so we can prepare the correct sample.": "Envie o número OE e a quantidade para que possamos preparar a amostra correta.",
    "What is the lead time?": "Qual é o prazo de entrega?",
    "Lead time depends on the part number and order quantity.": "O prazo de entrega depende do número da peça e da quantidade do pedido.",
    "Do you support private label packaging?": "Vocês oferecem embalagem com marca própria?",
    "How do I confirm that a part fits my vehicle?": "Como confirmo que uma peça se adapta ao meu veículo?",
    "fitment guide": "guia de aplicação", "Which markets do you supply?": "Quais mercados vocês atendem?",
    "Are your parts original equipment?": "Suas peças são equipamento original?", "Still need an answer?": "Ainda precisa de uma resposta?",
    "Send a short RFQ": "Enviar uma consulta rápida", "Contact our sales team": "Fale com nossa equipe de vendas",

    // 联系表单
    "RFQ form": "Formulário de consulta", "Your name *": "Seu nome *", "Email *": "E-mail *",
    "Company": "Empresa", "Country": "País", "Vehicle, engine and year": "Veículo, motor e ano",
    "Estimated quantity": "Quantidade estimada", "Enquiry type": "Tipo de consulta", "Quotation": "Orçamento",
    "Sample request": "Solicitação de amostra", "Fitment confirmation": "Confirmação de aplicação", "Other": "Outro",
    "Message": "Mensagem", "Replace": "Substituir", "YOUR_FORM_ID": "ID_DO_FORMULARIO",
    "Send enquiry": "Enviar consulta", "Prefer to talk now?": "Prefere falar agora?",
    "Chat on WhatsApp": "Conversar no WhatsApp", "What to include": "O que incluir",
    "Sourcing": "Fornecimento", "Our factory": "Nossa fábrica"
  };

  var DICTS = { es: ES, pt: PT };
  var HTML_LANG = { es: "es", pt: "pt-BR" };

  var RE = {
    kitFor: /^(.*?\b(?:Timing Kit|Kit))\s+for\s+(.+)$/i,
    tensionerFor: /^(.*?\bBelt Tensioner)\s+for\s+(.+)$/i
  };

  function translateText(node, dict) {
    var raw = node.nodeValue;
    if (!raw || !/[A-Za-z]{2}/.test(raw)) return;
    var trimmed = raw.trim();
    if (!trimmed) return;
    var out = null;
    if (dict[trimmed] !== undefined) {
      out = dict[trimmed];
    } else {
      var m;
      if ((m = trimmed.match(RE.kitFor))) {
        out = m[1] + " para " + m[2];
      } else if ((m = trimmed.match(RE.tensionerFor))) {
        out = m[1] + " para " + m[2];
      }
    }
    if (out !== null) node.nodeValue = raw.replace(trimmed, out);
  }

  function translateAttrs(root, dict) {
    var nodes = root.querySelectorAll("[title],[placeholder],[aria-label],[alt]");
    for (var i = 0; i < nodes.length; i++) {
      ["title", "placeholder", "aria-label", "alt"].forEach(function (a) {
        var v = nodes[i].getAttribute(a);
        if (v && dict[v.trim()] !== undefined) nodes[i].setAttribute(a, dict[v.trim()]);
      });
    }
  }

  function walk(root, dict) {
    var walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, null, false);
    var n;
    while ((n = walker.nextNode())) translateText(n, dict);
    translateAttrs(root, dict);
  }

  function updateButtons(lang) {
    var btns = document.querySelectorAll(".lang-btn");
    for (var i = 0; i < btns.length; i++) {
      var on = btns[i].getAttribute("data-lang") === lang;
      btns[i].classList.toggle("is-active", on);
      btns[i].setAttribute("aria-pressed", on ? "true" : "false");
    }
  }

  // 切换语言时重载，由 init 决定是否翻译，保证来回切换都是干净原文。
  function bindButtons() {
    document.addEventListener("click", function (e) {
      var t = e.target;
      var btn = (t && t.closest) ? t.closest(".lang-btn") : null;
      if (!btn) return;
      var lang = btn.getAttribute("data-lang");
      var current = localStorage.getItem(KEY) || "en";
      if (lang === current) return;
      localStorage.setItem(KEY, lang);
      window.location.reload();
    });
  }

  function init() {
    bindButtons();
    var saved = localStorage.getItem(KEY) || "en";
    if (DICTS[saved]) {
      walk(document.body, DICTS[saved]);
      document.documentElement.setAttribute("lang", HTML_LANG[saved]);
    }
    updateButtons(saved);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
