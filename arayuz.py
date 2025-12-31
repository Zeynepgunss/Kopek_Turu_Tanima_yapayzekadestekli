import gradio as gr
from transformers import pipeline
from PIL import Image
import os

MODEL_PATH = os.path.normpath(r"C:\Users\zeyne\OneDrive\Masaüstü\dog_proje\model_zeynep")


try:
    classifier = pipeline("image-classification", model=MODEL_PATH)
except Exception as e:
    classifier = None
    print(f"Model yükleme hatası: {e}")

def preprocess_image(img):
    """Görüntü ön işleme: 224x224 boyutlandırma ve merkezi kırpma"""
    if img is None:
        return None
    
    w, h = img.size
    aspect = w / h
    
    
    if aspect > 1:
        new_w, new_h = int(224 * aspect), 224
    else:
        new_w, new_h = 224, int(224 / aspect)
    
    img_resized = img.resize((new_w, new_h), Image.LANCZOS)
    
    
    left = (new_w - 224) // 2
    top = (new_h - 224) // 2
    return img_resized.crop((left, top, left + 224, top + 224))

def predict_dog(img):
    """Köpek türü tahmini"""
    if img is None:
        return None, "⚠️ Lütfen bir görüntü yükleyin.", create_status("error", "Görüntü bulunamadı.")
    
    if classifier is None:
        return None, "❌ Model yüklenemedi.", create_status("error", "Model yükleme hatası.")
    
    processed_img = preprocess_image(img)
    
    try:
        results = classifier(processed_img)
        top = results[0]
        breed = top['label']
        conf = top['score'] * 100
        
        
        result_md = f"# 🐕 Tahmin Edilen Tür\n\n**{breed}**\n\n**Güven Seviyesi:** {conf:.2f}%\n\n"
        
        if conf > 80:
            result_md += "✅ Yüksek güven - Tahmin çok güvenilir\n\n"
        elif conf > 60:
            result_md += "⚠️ Orta güven - Tahmin makul derecede güvenilir\n\n"
        else:
            result_md += "❗ Düşük güven - Tahmin belirsiz olabilir\n\n"
        
        result_md += "---\n\n## 📊 Detaylı Sonuçlar\n\n"
        
        for i, res in enumerate(results[:5], 1):
            score = res['score'] * 100
            bar = "█" * int(score / 2) + "░" * (50 - int(score / 2))
            result_md += f"**{i}. {res['label']}**\n{bar} {score:.2f}%\n\n"
        
        return processed_img, result_md, create_status("success", f"Analiz tamamlandı! En olası tür: {breed}")
        
    except Exception as e:
        return None, f"❌ **Hata:** {str(e)}", create_status("error", "Analiz başarısız")

def create_status(type, msg):
    """Durum mesajı HTML oluştur"""
    colors = {
        "success": ("d1fae5", "065f46", "10b981"),
        "error": ("fee2e2", "991b1b", "ef4444"),
        "info": ("dbeafe", "1e40af", "3b82f6")
    }
    bg, text, border = colors.get(type, colors["info"])
    icons = {"success": "✅", "error": "❌", "info": "ℹ️"}
    
    return gr.HTML(f"""
        <div style="background: #{bg}; color: #{text}; padding: 1rem; border-radius: 10px;
                    border-left: 4px solid #{border}; font-weight: 700; font-size: 1.05rem;">
            <strong>{icons[type]} {msg.split(':')[0]}:</strong> {':'.join(msg.split(':')[1:]) if ':' in msg else msg}
        </div>
    """)


css = """
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700;900&display=swap');
* { font-family: 'Poppins', sans-serif !important; }
.gradio-container { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important; padding: 2rem !important; }
.main-content { background: white; border-radius: 20px; padding: 2.5rem; box-shadow: 0 20px 60px rgba(0,0,0,0.3); max-width: 1400px; margin: 0 auto; }
.header-section { text-align: center; margin-bottom: 3rem; }
.header-section h1 { font-size: 2.8rem !important; font-weight: 700 !important; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent; margin-bottom: 0.5rem !important; }
.card { background: #f8f9fa; border-radius: 15px; padding: 2rem; box-shadow: 0 4px 15px rgba(0,0,0,0.08); height: 100%; }
.upload-area { border: 3px dashed #667eea !important; border-radius: 15px !important; background: white !important; padding: 3rem 2rem !important; transition: all 0.3s ease !important; min-height: 400px !important; }
.upload-area:hover { border-color: #764ba2 !important; background: #f0f4ff !important; transform: translateY(-5px); box-shadow: 0 10px 30px rgba(102,126,234,0.2); }
.btn-primary { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important; border: none !important; border-radius: 12px !important; padding: 1rem 2.5rem !important; font-size: 1.1rem !important; font-weight: 600 !important; color: white !important; box-shadow: 0 8px 20px rgba(102,126,234,0.4) !important; transition: all 0.3s ease !important; }
.btn-primary:hover { transform: translateY(-3px) !important; box-shadow: 0 12px 30px rgba(102,126,234,0.5) !important; }
.btn-secondary { background: #e0e7ff !important; border: none !important; border-radius: 12px !important; padding: 1rem 2.5rem !important; font-size: 1.1rem !important; font-weight: 600 !important; color: #667eea !important; transition: all 0.3s ease !important; }
.btn-secondary:hover { background: #c7d2fe !important; transform: translateY(-3px) !important; }
.result-card { background: linear-gradient(135deg, #f0f4ff 0%, #e0e7ff 100%); border-radius: 15px; padding: 2rem; margin-top: 1.5rem; box-shadow: 0 4px 15px rgba(102,126,234,0.15); }
.tip-box { background: #fef3c7; border-left: 4px solid #f59e0b; padding: 1rem; border-radius: 8px; margin-top: 1rem; font-size: 0.95rem; color: #92400e; }
"""

# Gradio arayüzü
with gr.Blocks(theme=gr.themes.Soft(), css=css, title="🐕 Köpek Türü Tanıma AI") as demo:
    with gr.Column(elem_classes="main-content"):
        
        gr.HTML('<div class="header-section"><h1>🐕 Köpek Türü Tanıma Sistemi</h1><p>Yapay Zeka ile Anında Tür Tespiti</p></div>')
        
        
        with gr.Row(equal_height=True):
            
            with gr.Column(scale=1, elem_classes="card"):
                gr.HTML('<h3>📤 Fotoğraf Yükleme</h3>')
                input_img = gr.Image(label="", type="pil", height=400, elem_classes="upload-area", sources=["upload", "clipboard"])
                gr.HTML('<div class="tip-box"><strong>💡 İpucu:</strong> En iyi sonuç için köpeğin net, merkezi ve iyi aydınlatılmış olduğu fotoğraflar kullanın.</div><br>')
                
                with gr.Row():
                    analyze_btn = gr.Button("🔍 Analiz Et", variant="primary", size="lg", elem_classes="btn-primary", scale=2)
                    clear_btn = gr.Button("🗑️ Temizle", variant="secondary", size="lg", elem_classes="btn-secondary", scale=1)
            
            
            with gr.Column(scale=1, elem_classes="card"):
                gr.HTML('<h3>📊 Analiz Sonuçları</h3>')
                status_msg = gr.HTML('<div style="background: #dbeafe; color: #1e40af; padding: 1rem; border-radius: 10px; border-left: 4px solid #3b82f6; font-weight: 700;"><strong>ℹ️ Hazır:</strong> Lütfen bir fotoğraf yükleyin ve "Analiz Et" butonuna tıklayın.</div>')
                gr.HTML("<br>")
                processed_img = gr.Image(label="İşlenmiş Görüntü (224×224)", height=300, interactive=False)
        
        
        with gr.Row():
            with gr.Column(elem_classes="result-card"):
                result_output = gr.Markdown("## 🎯 Tahmin Sonuçları\n\nBir fotoğraf yükleyip analiz ettiğinizde, sonuçlar burada görünecek.\n\n**Sistem şunları gösterecek:**\n- En olası köpek türü\n- Güven yüzdesi\n- Alternatif tahminler\n- Detaylı istatistikler")
        
        
        with gr.Row():
            with gr.Column():
                with gr.Accordion("📖 Nasıl Kullanılır?", open=False):
                    gr.Markdown("**1️⃣ Fotoğraf Yükle:** Upload alanına tıklayın veya sürükle-bırak yapın\n\n**2️⃣ Analiz Et:** 🔍 butonuna tıklayın\n\n**3️⃣ Sonuçları İncele:** Tahmin ve güven yüzdelerini görün\n\n**4️⃣ Yeni Analiz:** 🗑️ ile temizleyin")
            
            with gr.Column():
                with gr.Accordion("⚙️ Teknik Bilgiler", open=False):
                    gr.Markdown("**🤖 Model:** Transformers image classification\n\n**🖼️ İşleme:** 224×224 px, LANCZOS resampling, merkezi kırpma\n\n**📊 Çıktı:** Top 5 tahmin, güven analizi, görsel barlar")
        
        
        gr.HTML('<div style="text-align: center; padding: 2rem; color: #666; margin-top: 2rem; border-top: 2px solid #e5e7eb;"><p style="margin: 0;"><strong>🐕 Köpek Türü Tanıma AI</strong> | Powered by Transformers & Gradio | © 2025</p></div>')
    
    
    analyze_btn.click(
        fn=lambda: create_status("info", "İşleniyor... Fotoğraf analiz ediliyor"),
        inputs=[], outputs=[status_msg]
    ).then(
        fn=predict_dog, 
        inputs=[input_img], 
        outputs=[processed_img, result_output, status_msg]
    )
    
    clear_btn.click(
        fn=lambda: (None, None, "## 🎯 Tahmin Sonuçları\n\nBir fotoğraf yükleyip analiz ettiğinizde, sonuçlar burada görünecek.", create_status("info", "Temizlendi: Yeni bir analiz için fotoğraf yükleyebilirsiniz")),
        inputs=[], 
        outputs=[input_img, processed_img, result_output, status_msg]
    )
    
    input_img.change(
        fn=lambda: create_status("info", "Fotoğraf Yüklendi! Analiz etmek için 🔍 Analiz Et butonuna tıklayın"),
        inputs=[], outputs=[status_msg]
    )

if __name__ == "__main__":
    demo.launch(share=False, server_name="127.0.0.1", server_port=7860, show_error=True)