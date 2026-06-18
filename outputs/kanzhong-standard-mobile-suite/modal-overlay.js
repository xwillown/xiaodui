(function(){
  if (window.__kzModalOverlayInstalled) return;
  window.__kzModalOverlayInstalled = true;

  const modalActions = {
    'team.html': { join: 'team-modal-join-confirm.html' },
    'switch-team.html': { join: 'team-modal-join-confirm.html' },
    'my-teams.html': { exit: 'team-modal-exit-confirm.html', join: 'team-modal-join-confirm.html' },
    'recommend-product.html': { submit: 'submit-success.html' },
    'feedback.html': { submit: 'feedback-submit-success.html' },
    'upload-proof.html': { 'upload-product': 'upload-proof-sheet.html', 'upload-receipt': 'upload-proof-sheet.html' },
    'certificate.html': { save: 'certificate-received-modal.html', share: 'certificate-received-modal.html' },
    'all-certificates.html': { save: 'certificate-received-modal.html', share: 'certificate-received-modal.html' },
    'souvenir-claim.html': { submit: 'souvenir-apply-modal.html' },
    'review-recommendations.html': {
      pass: 'captain-approve-product-modal.html',
      reject: 'captain-reject-reason-modal.html',
      bulk: 'captain-approve-product-modal.html'
    },
    'review-feedback.html': {
      pass: 'captain-approve-feedback-modal.html',
      reject: 'feedback-supplement-request.html',
      supplement: 'feedback-supplement-request.html'
    },
    'select-monthly-products.html': { confirm: 'captain-save-config-success-modal.html' },
    'team-settings.html': { save: 'captain-save-config-success-modal.html' },
    'certificate-settings.html': { save: 'captain-save-config-success-modal.html' },
    'souvenir-settings.html': { save: 'captain-save-config-success-modal.html' },
    'bonus-ranking-settings.html': { save: 'captain-save-config-success-modal.html' }
  };

  function ensureStyle(){
    if (document.getElementById('kz-modal-overlay-style')) return;
    const style = document.createElement('style');
    style.id = 'kz-modal-overlay-style';
    style.textContent = `
      .kz-modal-overlay{
        position:fixed;
        inset:0;
        z-index:99999;
        display:flex;
        align-items:center;
        justify-content:center;
        padding:max(18px, env(safe-area-inset-top)) 18px max(18px, env(safe-area-inset-bottom));
        background:rgba(45,32,24,.68);
        backdrop-filter:blur(2px);
      }
      .kz-modal-frame-wrap{
        position:relative;
        width:min(430px, 100%);
        height:min(760px, calc(100svh - 36px));
        border-radius:22px;
        overflow:hidden;
        background:transparent;
        box-shadow:0 22px 58px rgba(25,12,6,.30);
      }
      .kz-modal-frame{
        width:100%;
        height:100%;
        border:0;
        display:block;
        background:transparent;
      }
      @media (max-width:430px){
        .kz-modal-overlay{padding:0;background:rgba(45,32,24,.66)}
        .kz-modal-frame-wrap{width:100%;height:100svh;border-radius:0;box-shadow:none}
      }
    `;
    document.head.appendChild(style);
  }

  function openModal(src){
    ensureStyle();
    document.querySelector('.kz-modal-overlay')?.remove();
    const overlay = document.createElement('div');
    overlay.className = 'kz-modal-overlay';
    overlay.innerHTML = `<div class="kz-modal-frame-wrap"><iframe class="kz-modal-frame" title="弹窗"></iframe></div>`;
    document.body.appendChild(overlay);
    document.documentElement.style.overflow = 'hidden';
    document.body.style.overflow = 'hidden';

    const frame = overlay.querySelector('iframe');
    frame.addEventListener('load', () => adaptEmbeddedModal(frame));
    frame.src = src;
    overlay.addEventListener('click', (event) => {
      if (event.target === overlay) closeModal();
    });
  }

  function adaptEmbeddedModal(frame){
    try {
      const doc = frame.contentDocument;
      if (!doc || doc.getElementById('kz-embedded-modal-style')) return;
      const style = doc.createElement('style');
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
      doc.head.appendChild(style);
    } catch (error) {
      // Same-origin local prototypes allow this; if a browser blocks it, the modal still opens.
    }
  }

  function closeModal(){
    document.querySelector('.kz-modal-overlay')?.remove();
    document.documentElement.style.overflow = '';
    document.body.style.overflow = '';
  }

  window.addEventListener('message', (event) => {
    if (!event.data || event.data.type !== 'kz-close-modal') return;
    closeModal();
    if (event.data.href) location.href = event.data.href;
  });

  window.addEventListener('click', (event) => {
    const actionEl = event.target.closest && event.target.closest('[data-action]');
    if (!actionEl) return;
    const page = location.pathname.split('/').pop() || 'index.html';
    const href = modalActions[page] && modalActions[page][actionEl.dataset.action];
    if (!href) return;
    event.preventDefault();
    event.stopPropagation();
    event.stopImmediatePropagation();
    openModal(href);
  }, true);
})();
