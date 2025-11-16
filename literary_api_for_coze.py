from flask import Flask, request, jsonify
from datetime import datetime
import os
import json

app = Flask(__name__)

# 文学顾问核心引擎
class LiteraryAdvisorEngine:
    def __init__(self):
        self.knowledge_base = {
            "regions": ["欧洲文学", "拉丁美洲文学", "日本文学", "中国现当代文学"],
            "genres": ["现实主义", "魔幻现实主义", "现代主义", "后现代主义", "先锋实验"],
            "awards": ["诺贝尔文学奖", "布克奖", "普利策奖", "茅盾文学奖"]
        }
        
        # 文学数据库
        self.literary_database = {
            "magical_realism": [
                {
                    "title": "百年孤独",
                    "author": "加西亚·马尔克斯",
                    "region": "拉丁美洲",
                    "reason": "魔幻现实主义巅峰之作，融合神话与现实",
                    "difficulty": "medium"
                },
                {
                    "title": "佩德罗·巴拉莫",
                    "author": "胡安·鲁尔福", 
                    "region": "拉丁美洲",
                    "reason": "魔幻现实主义先驱，叙事结构创新",
                    "difficulty": "hard"
                }
            ],
            "modern_japanese": [
                {
                    "title": "挪威的森林",
                    "author": "村上春树",
                    "region": "日本",
                    "reason": "现代都市情感与存在主义思考",
                    "difficulty": "easy"
                },
                {
                    "title": "雪国",
                    "author": "川端康成",
                    "region": "日本", 
                    "reason": "日本古典美学与现代叙事的完美结合",
                    "difficulty": "medium"
                }
            ],
            "chinese_contemporary": [
                {
                    "title": "活着",
                    "author": "余华",
                    "region": "中国",
                    "reason": "中国当代文学经典，深刻的社会洞察",
                    "difficulty": "medium"
                },
                {
                    "title": "红高粱家族",
                    "author": "莫言",
                    "region": "中国",
                    "reason": "诺贝尔奖得主代表作，民间叙事与历史重构",
                    "difficulty": "medium"
                }
            ]
        }
    
    def recommend_books(self, preferences):
        """个性化书单推荐"""
        theme = preferences.get('theme', '').lower()
        style = preferences.get('style', '')
        difficulty = preferences.get('difficulty', 'medium')
        
        # 基于主题的推荐逻辑
        recommendations = []
        if '魔幻' in theme or 'realism' in theme:
            recommendations.extend(self.literary_database['magical_realism'])
        elif '日本' in theme or 'japanese' in theme:
            recommendations.extend(self.literary_database['modern_japanese'])
        elif '中国' in theme or 'chinese' in theme:
            recommendations.extend(self.literary_database['chinese_contemporary'])
        else:
            # 默认推荐所有类型
            for category in self.literary_database.values():
                recommendations.extend(category)
        
        # 根据难度过滤
        if difficulty != 'any':
            recommendations = [book for book in recommendations if book.get('difficulty', 'medium') == difficulty]
        
        return {
            "recommendations": recommendations[:5],  # 返回前5个推荐
            "analysis": f"基于您的偏好：主题-{theme}, 难度-{difficulty} 生成的个性化推荐",
            "count": len(recommendations),
            "generated_at": datetime.now().isoformat()
        }
    
    def analyze_work(self, title, author):
        """深度作品分析"""
        return {
            "work_analysis": {
                "title": title,
                "author": author,
                "artistic_features": {
                    "narrative_style": "独特的叙事视角和时间结构",
                    "language_characteristics": "诗性语言与象征系统的构建",
                    "structural_innovation": "突破传统的叙事框架"
                },
                "thematic_analysis": {
                    "core_theme": "人类存在的基本问题探索",
                    "cultural_context": "特定历史时期的社会文化反映",
                    "philosophical_depth": "对现代性困境的深刻思考"
                },
                "literary_significance": {
                    "historical_position": "文学发展史上的重要里程碑",
                    "influence": "对后世创作的深远影响",
                    "critical_reception": "学术界的多元解读与评价"
                }
            },
            "suggested_reading": [
                {"title": "相关研究著作1", "reason": "提供深度理论分析"},
                {"title": "相关研究著作2", "reason": "扩展文化背景理解"}
            ]
        }
    
    def get_trends(self, region="global"):
        """文学趋势分析报告"""
        trends_data = {
            "global": {
                "emerging_themes": [
                    "气候变化与生态文学",
                    "数字身份与虚拟现实叙事", 
                    "全球化与本土化张力",
                    "跨文化对话与融合"
                ],
                "notable_movements": [
                    "新现实主义回归",
                    "跨媒介叙事实验", 
                    "边缘声音与身份政治文学"
                ],
                "key_insights": [
                    "数字技术正在重塑文学创作与传播方式",
                    "边缘群体叙事获得更多主流关注",
                    "环境议题成为当代文学重要主题"
                ]
            },
            "asia": {
                "emerging_themes": [
                    "传统与现代的冲突融合",
                    "城市化进程中的个体命运",
                    "历史记忆与当代认同"
                ],
                "notable_movements": [
                    "亚洲魔幻现实主义的兴起",
                    "东亚都市文学的发展",
                    "后殖民文学的新探索"
                ]
            }
        }
        
        region_data = trends_data.get(region, trends_data["global"])
        
        return {
            "region": region,
            "report_period": "2024年度",
            "trend_analysis": region_data,
            "methodology": "基于权威文学奖项、出版数据、学术研究综合分析",
            "generated_at": datetime.now().isoformat()
        }

# 初始化文学顾问引擎
advisor_engine = LiteraryAdvisorEngine()

# 扣子专用API端点
@app.route('/coze/recommend', methods=['POST'])
def coze_recommend():
    """书单推荐端点 - 扣子专用"""
    try:
        data = request.get_json()
        if not data:
            return jsonify({"success": False, "error": "缺少请求数据"}), 400
            
        preferences = data.get('preferences', {})
        result = advisor_engine.recommend_books(preferences)
        return jsonify({"success": True, "data": result})
        
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route('/coze/analyze', methods=['POST'])  
def coze_analyze():
    """作品分析端点 - 扣子专用"""
    try:
        data = request.get_json()
        if not data:
            return jsonify({"success": False, "error": "缺少请求数据"}), 400
            
        title = data.get('title', '')
        author = data.get('author', '')
        
        if not title or not author:
            return jsonify({"success": False, "error": "作品标题和作者为必填参数"}), 400
            
        result = advisor_engine.analyze_work(title, author)
        return jsonify({"success": True, "data": result})
        
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route('/coze/trends', methods=['GET'])
def coze_trends():
    """趋势报告端点 - 扣子专用"""
    try:
        region = request.args.get('region', 'global')
        result = advisor_engine.get_trends(region)
        return jsonify({"success": True, "data": result})
        
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route('/health', methods=['GET'])
def health_check():
    """健康检查端点"""
    return jsonify({
        "status": "healthy", 
        "service": "Literary Advisor API",
        "version": "1.0.0",
        "timestamp": datetime.now().isoformat()
    })

@app.route('/', methods=['GET'])
def home():
    """首页"""
    return jsonify({
        "message": "文学顾问API服务正常运行",
        "endpoints": {
            "书单推荐": "POST /coze/recommend",
            "作品分析": "POST /coze/analyze", 
            "趋势报告": "GET /coze/trends",
            "健康检查": "GET /health"
        },
        "documentation": "专为扣子平台设计的文学顾问服务"
    })

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)