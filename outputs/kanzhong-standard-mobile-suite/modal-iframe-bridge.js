(function(){
  if (window.parent === window) return;

  function adaptLayout(){
    if (document.getElementById('kz-embedded-modal-style')) return;
    const style = document.createElement('style');
    style.id = 'kz-embedded-modal-style';
    style.textContent = `
      html, body{
        width:100% !important;
        height:100% !important;
        min-height:0 !important;
        margin:0 !important;
        background:transparent !important;
        overflow:hidden !important;
      }
      body.solo .page,
      .page{
        position:fixed !important;
        inset:0 !important;
        display:grid !important;
        place-items:center !important;
        width:100% !important;
        max-width:none !important;
        height:100% !important;
        min-height:0 !important;
        padding:0 !important;
        background:transparent !important;
      }
      body.solo .phone,
      .phone{
        position:relative !important;
        width:100% !important;
        max-width:none !important;
        height:100% !important;
        min-height:0 !important;
        border-radius:0 !important;
        overflow:visible !important;
        background:transparent !important;
        box-shadow:none !important;
      }
      .mock{display:none !important}
      .modal{
        position:relative !important;
        left:auto !important;
        top:auto !important;
        transform:none !important;
        width:min(388px, calc(100% - 28px)) !important;
        max-height:calc(100% - 28px) !important;
        overflow:auto !important;
        border-radius:20px !important;
        box-shadow:0 22px 58px rgba(25,12,6,.30) !important;
      }
      .modal h1{
        font-size:clamp(27px, 6vw, 32px) !important;
        white-space:normal !important;
      }
      .modal p{
        font-size:clamp(15px, 3.7vw, 17px) !important;
      }
      .hero{
        width:clamp(116px, 32vw, 158px) !important;
        height:clamp(100px, 28vw, 138px) !important;
      }
      .config-row{
        grid-template-columns:38px minmax(0, 1fr) 28px !important;
        gap:10px !important;
      }
      .config-row b,
      .config-row small{
        display:block !important;
        max-width:100% !important;
        white-space:nowrap !important;
        overflow:hidden !important;
        text-overflow:ellipsis !important;
      }
      .config-row img{width:34px !important;height:34px !important;object-fit:contain !important}
      .btns{gap:12px !important}
      .btn{height:54px !important;font-size:clamp(17px, 4vw, 20px) !important;white-space:nowrap !important}
      @media (max-width:430px){
        .modal{
          width:calc(100% - 28px) !important;
          max-height:calc(100% - 22px) !important;
          padding:24px 18px 20px !important;
        }
        .btns{grid-template-columns:1fr 1fr !important}
      }
    `;
    document.head.appendChild(style);
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', adaptLayout, { once: true });
  } else {
    adaptLayout();
  }

  document.addEventListener('click', function(event){
    const go = event.target.closest && event.target.closest('[data-go]');
    if (!go) return;
    event.preventDefault();
    event.stopPropagation();
    event.stopImmediatePropagation();
    const href = go.classList.contains('close') ? '' : (go.dataset.go || '');
    window.parent.postMessage({ type: 'kz-close-modal', href }, '*');
  }, true);
})();
