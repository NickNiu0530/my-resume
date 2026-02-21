import os
import requests
import json
from youtube_transcript_api import YouTubeTranscriptApi
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

FEISHU_APP_ID = os.getenv('FEISHU_APP_ID', 'your_feishu_app_id')
FEISHU_APP_SECRET = os.getenv('FEISHU_APP_SECRET', 'your_feishu_app_secret')
DOUBAO_API_KEY = os.getenv('DOUBAO_API_KEY', 'your_doubao_api_key')
DOUBAO_MODEL = "doubao-1-5-pro-32k-250115"

def get_video_info(video_url):
    """获取视频信息"""
    video_id = video_url.split('v=')[1].split('&')[0] if 'v=' in video_url else video_url
    return video_id

def download_subtitle(video_id):
    """下载YouTube字幕"""
    print(f"\n{'='*80}")
    print(f"正在下载字幕...")
    print(f"{'='*80}")
    
    try:
        api = YouTubeTranscriptApi()
        transcript = api.fetch(video_id, languages=['en', 'en-US'])
        
        print(f"✅ 成功获取 {len(transcript)} 条字幕")
        
        if not os.path.exists('subtitles'):
            os.makedirs('subtitles')
        
        txt_path = f'subtitles/{video_id}.txt'
        
        txt_content = []
        for item in transcript:
            txt_content.append(item.text)
        
        with open(txt_path, 'w', encoding='utf-8') as f:
            f.write('\n'.join(txt_content))
        
        print(f"✅ 字幕已保存到: {txt_path}")
        
        return txt_path
        
    except Exception as e:
        print(f"❌ 下载字幕时出错: {e}")
        import traceback
        traceback.print_exc()
        return None

def process_subtitle(txt_path):
    """处理字幕内容，转换为飞书文档格式"""
    print(f"\n{'='*80}")
    print(f"正在处理字幕内容...")
    print(f"{'='*80}")
    
    try:
        with open(txt_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        lines = content.split('\n')
        
        blocks = []
        current_paragraph = []
        
        for line in lines:
            line = line.strip()
            if not line:
                if current_paragraph:
                    paragraph_text = ' '.join(current_paragraph)
                    blocks.append({
                        "block_type": 2,
                        "text": {
                            "elements": [
                                {
                                    "text_run": {
                                        "content": paragraph_text
                                    }
                                }
                            ]
                        }
                    })
                    current_paragraph = []
            else:
                current_paragraph.append(line)
        
        if current_paragraph:
            paragraph_text = ' '.join(current_paragraph)
            blocks.append({
                "block_type": 2,
                "text": {
                    "elements": [
                        {
                            "text_run": {
                                "content": paragraph_text
                            }
                        }
                    ]
                }
            })
        
        print(f"✅ 处理完成，生成了 {len(blocks)} 个块")
        
        return blocks
        
    except Exception as e:
        print(f"❌ 处理字幕时出错: {e}")
        import traceback
        traceback.print_exc()
        return None

def translate_with_doubao(text):
    """使用豆包API翻译文本"""
    print(f"\n{'='*80}")
    print(f"正在使用豆包API进行翻译（模型: {DOUBAO_MODEL}）...")
    print(f"{'='*80}")
    
    url = "https://ark.cn-beijing.volces.com/api/v3/chat/completions"
    
    headers = {
        "Authorization": f"Bearer {DOUBAO_API_KEY}",
        "Content-Type": "application/json"
    }
    
    max_length = 3000
    if len(text) > max_length:
        chunks = []
        current_chunk = ""
        sentences = text.split('\n')
        
        for sentence in sentences:
            if len(current_chunk + sentence) < max_length:
                current_chunk += sentence + "\n"
            else:
                if current_chunk.strip():
                    chunks.append(current_chunk.strip())
                current_chunk = sentence + "\n"
        
        if current_chunk.strip():
            chunks.append(current_chunk.strip())
        
        translated_chunks = []
        for i, chunk in enumerate(chunks):
            print(f"正在翻译第 {i+1}/{len(chunks)} 段...")
            
            payload = {
                "model": DOUBAO_MODEL,
                "messages": [
                    {
                        "role": "system",
                        "content": """你是一位专业的医学英语翻译专家，精通临床医学、基础医学等领域的中英双语术语转换。请将以下医学相关的英文字幕翻译成中文，严格遵循以下要求：

1. 【术语精准】所有医学术语必须使用中国医药科技出版社或人民卫生出版社出版的权威医学词典中的标准中文译名，首次出现时必须在中文译文后用括号标注英文原文；
2. 【术语区分】如果字幕中同时出现口语化医学表达和专业医学术语，请将口语化表达转换为对应的专业术语，并标注原文；
3. 【准确性优先】医学术语的准确性是第一位的，在保证准确的前提下，尽量让译文流畅自然；
4. 【长句处理】医学英文长句需拆分为符合中文医学文献表达习惯的短句，避免歧义；
5. 【逻辑保留】严格保留原文的医学逻辑、数据和重点信息，适合作为医学学习资料使用。

现在请翻译以下内容："""
                    },
                    {
                        "role": "user",
                        "content": chunk
                    }
                ],
                "temperature": 0.7,
                "max_tokens": 4000
            }
            
            response = requests.post(url, headers=headers, json=payload, timeout=60)
            
            if response.status_code == 200:
                data = response.json()
                translated_chunk = data['choices'][0]['message']['content']
                translated_chunks.append(translated_chunk)
            else:
                print(f"豆包API调用失败: {response.text}")
                return None
        
        return '\n\n'.join(translated_chunks)
    else:
        payload = {
            "model": DOUBAO_MODEL,
            "messages": [
                {
                    "role": "system",
                    "content": """你是一位专业的医学英语翻译专家，精通临床医学、基础医学等领域的中英双语术语转换。请将以下医学相关的英文字幕翻译成中文，严格遵循以下要求：

1. 【术语精准】所有医学术语必须使用中国医药科技出版社或人民卫生出版社出版的权威医学词典中的标准中文译名，首次出现时必须在中文译文后用括号标注英文原文；
2. 【术语区分】如果字幕中同时出现口语化医学表达和专业医学术语，请将口语化表达转换为对应的专业术语，并标注原文；
3. 【准确性优先】医学术语的准确性是第一位的，在保证准确的前提下，尽量让译文流畅自然；
4. 【长句处理】医学英文长句需拆分为符合中文医学文献表达习惯的短句，避免歧义；
5. 【逻辑保留】严格保留原文的医学逻辑、数据和重点信息，适合作为医学学习资料使用。

现在请翻译以下内容："""
                },
                {
                    "role": "user",
                    "content": text
                }
            ],
            "temperature": 0.7,
            "max_tokens": 4000
        }
        
        response = requests.post(url, headers=headers, json=payload, timeout=60)
        
        if response.status_code == 200:
            data = response.json()
            translated_text = data['choices'][0]['message']['content']
            print("✅ 豆包翻译完成")
            return translated_text
        else:
            print(f"❌ 豆包API调用失败: {response.text}")
            return None

def process_translated_content(translated_text):
    """处理翻译后的内容，转换为飞书文档格式"""
    print(f"\n{'='*80}")
    print(f"正在处理翻译后的内容...")
    print(f"{'='*80}")
    
    try:
        lines = translated_text.split('\n')
        
        blocks = []
        current_paragraph = []
        
        for line in lines:
            line = line.strip()
            if not line:
                if current_paragraph:
                    paragraph_text = ' '.join(current_paragraph)
                    blocks.append({
                        "block_type": 2,
                        "text": {
                            "elements": [
                                {
                                    "text_run": {
                                        "content": paragraph_text
                                    }
                                }
                            ]
                        }
                    })
                    current_paragraph = []
            else:
                current_paragraph.append(line)
        
        if current_paragraph:
            paragraph_text = ' '.join(current_paragraph)
            blocks.append({
                "block_type": 2,
                "text": {
                    "elements": [
                        {
                            "text_run": {
                                "content": paragraph_text
                            }
                        }
                    ]
                }
            })
        
        print(f"✅ 处理完成，生成了 {len(blocks)} 个块")
        
        return blocks
        
    except Exception as e:
        print(f"❌ 处理翻译内容时出错: {e}")
        import traceback
        traceback.print_exc()
        return None

def get_feishu_tenant_access_token():
    """获取飞书租户访问令牌"""
    print(f"\n{'='*80}")
    print(f"正在获取飞书访问令牌...")
    print(f"{'='*80}")
    
    url = "https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal"
    payload = {
        "app_id": FEISHU_APP_ID,
        "app_secret": FEISHU_APP_SECRET
    }
    
    try:
        response = requests.post(url, json=payload)
        if response.status_code == 200:
            data = response.json()
            access_token = data.get('tenant_access_token')
            print("✅ 飞书访问令牌获取成功")
            return access_token
        else:
            print(f"❌ 获取飞书访问令牌失败: {response.text}")
            return None
    except Exception as e:
        print(f"❌ 获取飞书访问令牌时出错: {e}")
        return None

def create_feishu_document(title, blocks):
    """创建飞书文档并添加内容"""
    print(f"\n{'='*80}")
    print(f"正在创建飞书文档...")
    print(f"{'='*80}")
    
    access_token = get_feishu_tenant_access_token()
    if not access_token:
        return None
    
    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json; charset=utf-8"
    }
    
    create_url = "https://open.feishu.cn/open-apis/docx/v1/documents"
    create_payload = {
        "title": title
    }
    
    response = requests.post(create_url, headers=headers, json=create_payload)
    if response.status_code != 200:
        print(f"❌ 创建文档失败: {response.text}")
        return None
    
    data = response.json()
    document_id = data.get('data', {}).get('document', {}).get('document_id')
    print(f"✅ 文档创建成功，ID: {document_id}")
    
    create_block_url = f"https://open.feishu.cn/open-apis/docx/v1/documents/{document_id}/blocks/{document_id}/children"
    
    batch_size = 10
    for i in range(0, len(blocks), batch_size):
        batch = blocks[i:i+batch_size]
        
        block_payload = {
            "children": batch
        }
        
        print(f"正在添加第 {i+1}-{min(i+batch_size, len(blocks))} 个块...")
        
        try:
            response = requests.post(create_block_url, headers=headers, json=block_payload)
            if response.status_code != 200:
                print(f"❌ 添加块失败: {response.text}")
                return None
        except Exception as e:
            print(f"❌ 添加块时出错: {e}")
            return None
    
    print("✅ 所有块添加成功")
    
    doc_url = f"https://feishu.cn/docx/{document_id}"
    print(f"✅ 文档链接: {doc_url}")
    
    return doc_url

def process_youtube_to_feishu(video_url, title=None, translate=True):
    """完整的处理流程：YouTube视频 -> 字幕 -> 翻译 -> 飞书文档"""
    print(f"\n{'='*80}")
    print(f"YouTube视频自动化处理系统")
    print(f"{'='*80}")
    print(f"视频链接: {video_url}")
    
    video_id = get_video_info(video_url)
    print(f"视频ID: {video_id}")
    
    if not title:
        title = f"YouTube视频字幕 - {video_id}"
    
    print(f"文档标题: {title}")
    
    txt_path = download_subtitle(video_id)
    if not txt_path:
        print("\n❌ 字幕下载失败，终止流程")
        return None
    
    if translate:
        with open(txt_path, 'r', encoding='utf-8') as f:
            subtitle_content = f.read()
        
        translated_text = translate_with_doubao(subtitle_content)
        if not translated_text:
            print("\n❌ 翻译失败，终止流程")
            return None
        
        blocks = process_translated_content(translated_text)
        if not blocks:
            print("\n❌ 翻译内容处理失败，终止流程")
            return None
        
        title = f"{title} - 中文翻译"
    else:
        blocks = process_subtitle(txt_path)
        if not blocks:
            print("\n❌ 字幕处理失败，终止流程")
            return None
    
    doc_url = create_feishu_document(title, blocks)
    if not doc_url:
        print("\n❌ 飞书文档创建失败，终止流程")
        return None
    
    print(f"\n{'='*80}")
    print(f"🎉 处理完成！")
    print(f"{'='*80}")
    print(f"文档链接: {doc_url}")
    print(f"{'='*80}")
    
    return doc_url

if __name__ == "__main__":
    video_url = "https://www.youtube.com/watch?v=_sZouyV1Q9M"
    title = "Why Cancer is So Hard to Kill"
    
    doc_url = process_youtube_to_feishu(video_url, title, translate=True)
    
    if doc_url:
        print(f"\n✅ 成功！文档已上传到飞书")
        print(f"📄 文档链接: {doc_url}")
    else:
        print(f"\n❌ 处理失败")
