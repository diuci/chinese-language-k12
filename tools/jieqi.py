#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""阶段 7 · 二十四节气 24 篇（自产 CC BY 4.0；三候名目据公版《月令七十二候集解》；诗词取自库内）。

产物：jieqi/<节气>.md + data/jieqi.json + data/jieqi-checksums.json。
用法：python tools/jieqi.py [--check|--selftest]
"""
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'jieqi'
DATA = ROOT / 'data' / 'jieqi.json'
SUMS = ROOT / 'data' / 'jieqi-checksums.json'
POEMS = ROOT / 'data' / 'poems.json'

# (slug, 名称, 拼音, 季节, 公历日期, 简介, 三候[(名目, 说明)], 习俗[3+], 诗库 id, 引诗, 一句话记忆)
J = [
    ('lichun', '立春', 'lì chūn', '春', '2月3—5日',
     '二十四节气之首，太阳到达黄经 315°。东风送暖，冰雪渐融，万物开始复苏，是春季的起点。',
     [('东风解冻', '东风送暖，河湖与土地的冰冻开始消融。'),
      ('蛰虫始振', '蛰伏在土中的虫类渐渐苏醒，开始活动。'),
      ('鱼陟负冰', '鱼儿向上游到还带着薄冰的水面附近。')],
     ['咬春：吃春饼、春卷、萝卜，寓意咬住春天、迎新纳福。',
      '打春牛：用鞭打春牛的形式提醒农人备耕，祈愿一年风调雨顺。',
      '迎春：贴春字、挂春幡，出门踏春，迎接新一轮生长。'],
     'yuanri', '爆竹声中一岁除，春风送暖入屠苏。',
     '东风解冻，寒随一夜去，春从今天来。'),
    ('yushui', '雨水', 'yǔ shuǐ', '春', '2月18—20日',
     '太阳到达黄经 330°。气温回升，降水由雪转雨、逐渐增多，草木在细雨里开始萌动。',
     [('獭祭鱼', '水獭捕鱼后把鱼摆在岸边，如同陈列祭品。'),
      ('候雁北', '大雁结束南方越冬，开始向北迁徙。'),
      ('草木萌动', '草木在春雨滋润下抽出嫩芽。')],
     ['接寿：部分地方有雨水节回娘屋、送罐罐肉的习俗，表达感恩。',
      '占稻色：华南一带爆糯米花，以米花多少卜稻谷收成。',
      '备耕：整修沟渠、选种育苗，为春耕做准备。'],
     'chunyexiyu', '好雨知时节，当春乃发生。',
     '好雨知时节，冰雪化作春雨，草木悄悄萌动。'),
    ('jingzhe', '惊蛰', 'jīng zhé', '春', '3月5—7日',
     '太阳到达黄经 345°。春雷渐响，蛰伏的虫类渐渐苏醒，田野进入春耕节奏。',
     [('桃始华', '桃花开始绽放。'),
      ('仓庚鸣', '黄鹂感春阳而鸣叫。'),
      ('鹰化为鸠', '古人见鹰减少、鸠鸟增多，误以为鹰化成了鸠。')],
     ['吃梨：梨润燥生津，也取“与害虫别离”的好口彩。',
      '扫虫：清理房屋角落与田间杂草，寓意驱虫防疫。',
      '蒙鼓皮：古人认为惊蛰雷声启蛰，有蒙鼓应雷的习俗。'],
     'huichongchunjiang', '竹外桃花三两枝，春江水暖鸭先知。',
     '一声春雷万物醒，桃花开、春耕忙。'),
    ('chunfen', '春分', 'chūn fēn', '春', '3月20—22日',
     '太阳到达黄经 0°。昼夜几乎平分，此后北半球白昼渐长，春意正盛。',
     [('玄鸟至', '燕子从南方飞回。'),
      ('雷乃发声', '春雷开始响起。'),
      ('始电', '闪电随之出现。')],
     ['竖蛋：选一枚匀称鸡蛋立起来，试试手气与耐心。',
      '吃春菜：采春菜煮春汤，寓意清润平安。',
      '放风筝：趁东风放纸鸢，把一冬的沉闷放上天空。'],
     'cunju', '草长莺飞二月天，拂堤杨柳醉春烟。',
     '昼夜平分，玄鸟归来，春色正居中。'),
    ('qingming', '清明', 'qīng míng', '春', '4月4—6日',
     '太阳到达黄经 15°。天气清朗，草木繁茂，既有慎终追远的思念，也有踏青迎春的轻快。',
     [('桐始华', '桐树开始开花。'),
      ('田鼠化为鴽', '田鼠躲回洞里，鹌鹑一类小鸟活跃在田间。'),
      ('虹始见', '雨后天边开始出现彩虹。')],
     ['扫墓祭祖：除草培土，献花寄思，感念先人与来处。',
      '踏青：到郊外赏春、荡秋千、蹴鞠，感受清明春色。',
      '插柳：门前插柳枝，旧时还有戴柳环的习俗，寓意思念与生命力。'],
     'qingming', '清明时节雨纷纷，路上行人欲断魂。',
     '清明天清地明，扫墓寄哀思，踏青看新绿。'),
    ('guyu', '谷雨', 'gǔ yǔ', '春', '4月19—21日',
     '太阳到达黄经 30°。雨生百谷，这是春季最后一个节气，降水增多，适宜播种移苗。',
     [('萍始生', '水面开始长出浮萍。'),
      ('鸣鸠拂其羽', '斑鸠梳理羽毛、鸣叫求偶。'),
      ('戴胜降于桑', '戴胜鸟落到桑树上，提醒人们采桑养蚕。')],
     ['喝谷雨茶：采谷雨前后新茶，清香正盛。',
      '赏牡丹：谷雨前后牡丹盛开，故牡丹又称“谷雨花”。',
      '吃香椿：北方此时香椿鲜嫩，另有沿海祭海祈丰年的习俗。'],
     'wanchun', '草树知春不久归，百般红紫斗芳菲。',
     '雨生百谷，留住最后一抹春光。'),
    ('lixia', '立夏', 'lì xià', '夏', '5月5—7日',
     '太阳到达黄经 45°。夏季开始，气温升高，万物由生转长，田野一天比一天热闹。',
     [('蝼蝈鸣', '田间蛙类（一说蝼蛄）开始鸣叫。'),
      ('蚯蚓出', '土壤湿润，蚯蚓钻出地面。'),
      ('王瓜生', '王瓜藤蔓迅速生长。')],
     ['称人：立夏称体重，寓意一夏不消瘦、健康有力。',
      '斗蛋：煮鸡蛋装在彩线网兜里，孩子们碰蛋比输赢。',
      '尝三新：尝樱桃、青梅、新麦等时令食物，感受初夏滋味。'],
     'xiaochi', '小荷才露尖尖角，早有蜻蜓立上头。',
     '春尽夏来，青蛙开口，万物用力生长。'),
    ('xiaoman', '小满', 'xiǎo mǎn', '夏', '5月20—22日',
     '太阳到达黄经 60°。夏熟作物籽粒开始灌浆饱满，但尚未完全成熟，所以叫“小满”。',
     [('苦菜秀', '苦菜抽穗开花，正值可食。'),
      ('靡草死', '细软喜阴的草类在日晒下枯死。'),
      ('麦秋至', '麦子接近成熟，到了收获的时节。')],
     ['祭车神：旧时在水车前祭拜，祈愿灌溉顺利、雨水充足。',
      '动三车：水车、油车、丝车相继忙起来，进入夏忙。',
      '吃苦菜：苦菜正当季，取其清热解暑的时节滋味。'],
     'sishitianyuan-25', '梅子金黄杏子肥，麦花雪白菜花稀。',
     '麦粒渐满未全满，留一点余地，等成熟。'),
    ('mangzhong', '芒种', 'máng zhòng', '夏', '6月5—7日',
     '太阳到达黄经 75°。有芒的麦子成熟收割，有芒的稻谷及时播种，是一年里最忙的农时。',
     [('螳螂生', '去年深秋产下的螳螂卵孵化出小螳螂。'),
      ('鵙始鸣', '伯劳鸟开始在枝头鸣叫。'),
      ('反舌无声', '善于模仿鸟鸣的反舌鸟停止鸣叫。')],
     ['送花神：旧俗在花神退位时以彩绳系花枝，饯别春天。',
      '煮梅：青梅酸涩，煮成梅子酒或糖渍梅，正是时令。',
      '收麦插秧：北方抢收麦子，南方忙着插秧，所以又叫“忙种”。'],
     'xiangcunsiyue', '绿遍山原白满川，子规声里雨如烟。',
     '有芒快收，有谷快种，忙中种下希望。'),
    ('xiazhi', '夏至', 'xià zhì', '夏', '6月21—22日',
     '太阳到达黄经 90°。北半球白昼最长、正午太阳高度最高，此后白昼渐短，暑热正式开场。',
     [('鹿角解', '鹿角开始脱落，古人观察到的鹿类换角由此开始。'),
      ('蜩始鸣', '知了开始高声鸣叫。'),
      ('半夏生', '半夏这种喜阴药草开始生长。')],
     ['吃面：冬至饺子夏至面，尝尝新麦做的凉面或阳春面。',
      '祭祖：古时夏至有祭神祀祖的习俗，祈求消灾年丰。',
      '赠扇避伏：亲友互赠扇子、香囊，取清凉避暑之意。'],
     'jingcisi', '接天莲叶无穷碧，映日荷花别样红。',
     '白昼最长的一天，暑热开幕，鹿角知时解。'),
    ('xiaoshu', '小暑', 'xiǎo shǔ', '夏', '7月6—8日',
     '太阳到达黄经 105°。暑气初盛，天气渐热，但还没有到一年中最热的时候。',
     [('温风至', '风中带着热浪，不再有凉意。'),
      ('蟋蟀居宇', '蟋蟀离开田野，到庭院墙角避暑。'),
      ('鹰始鸷', '幼鹰在凉爽高处学习飞翔与搏击。')],
     ['晒书晒衣：趁阳光充足翻晒书籍衣物，防潮防蛀。',
      '食新：尝新米、新蔬，感谢自然的馈赠。',
      '吃藕：小暑前后莲藕鲜嫩，凉拌或煲汤都清爽。'],
     'xijiangyue', '明月别枝惊鹊，清风半夜鸣蝉。',
     '温风初至，蝉声渐响，真正的大热还在后头。'),
    ('dashu', '大暑', 'dà shǔ', '夏', '7月22—24日',
     '太阳到达黄经 120°。一年中最热的时段，高温多雨，雷阵雨说来就来。',
     [('腐草为萤', '古人见萤火虫在腐草间飞舞，误以为腐草化成了萤火虫。'),
      ('土润溽暑', '土地湿润，空气闷热。'),
      ('大雨时行', '雷雨频繁，时常突降大雨。')],
     ['喝伏茶：用金银花、夏枯草等煎煮凉茶，免费供路人解暑。',
      '吃仙草：南方吃仙草冻、烧仙草，清凉去暑。',
      '斗蟋蟀：旧时人们在大暑前后斗蟋蟀消夏；沿海则有送大暑船的习俗。'],
     'wanghulou', '黑云翻墨未遮山，白雨跳珠乱入船。',
     '一年最热，雷雨脾气大，伏茶消长夏。'),
    ('liqiu', '立秋', 'lì qiū', '秋', '8月7—9日',
     '太阳到达黄经 135°。秋季开始，暑气未消，但凉风与早晚温差已经悄悄出现。',
     [('凉风至', '偏北的风带来凉意。'),
      ('白露降', '清晨草木上凝出白色露珠。'),
      ('寒蝉鸣', '寒蝉感阴气而鸣叫。')],
     ['贴秋膘：暑热之后胃口渐开，吃炖肉补充体力。',
      '啃秋：立秋吃西瓜，寓意咬住秋天、防秋燥。',
      '晒秋：山区农家把辣椒、玉米、南瓜摊在屋顶晾晒，色彩满院。'],
     'qiuci', '自古逢秋悲寂寥，我言秋日胜春朝。',
     '凉风至、白露降，暑气还在，秋已悄然上场。'),
    ('chushu', '处暑', 'chǔ shǔ', '秋', '8月22—24日',
     '太阳到达黄经 150°。“处”是终止、躲藏，暑气渐退，天气转凉，秋收将近。',
     [('鹰乃祭鸟', '老鹰捕鸟后先陈列再食用。'),
      ('天地始肃', '天地间开始呈现草木凋零的肃杀之气。'),
      ('禾乃登', '黍、稷、稻等谷物成熟，可以收割。')],
     ['吃鸭子：处暑前后鸭肉肥美，南方有吃鸭、送鸭的习俗。',
      '开渔节：沿海渔民休渔结束，张帆出海，祈愿鱼虾满仓。',
      '放河灯：入夜把河灯放入水中，寄托思念与平安的心愿。'],
     'shanjuqiuming', '空山新雨后，天气晚来秋。',
     '处是躲藏，暑气退场，天地开始转凉收束。'),
    ('bailu', '白露', 'bái lù', '秋', '9月7—9日',
     '太阳到达黄经 165°。夜里水汽凝成露珠，昼夜温差加大，秋意一天比一天浓。',
     [('鸿雁来', '大雁排成队形向南飞。'),
      ('玄鸟归', '燕子飞回南方越冬。'),
      ('群鸟养羞', '群鸟开始储藏食物，准备过冬。')],
     ['收清露：清晨收集草叶上的露水，旧时用来煮茶或入药。',
      '喝白露茶：白露前后茶叶清香甘醇，正适合慢饮。',
      '酿白露米酒：南方用新米酿一坛米酒；福州有白露吃龙眼的习俗。'],
     'jianjia', '蒹葭苍苍，白露为霜。',
     '露从今夜白，雁南飞、燕归去，秋色渐深。'),
    ('qiufen', '秋分', 'qiū fēn', '秋', '9月22—24日',
     '太阳到达黄经 180°。昼夜再次近乎平分，此后北半球夜渐长，秋收秋种一同忙起来。',
     [('雷始收声', '雷声减少，渐渐停止。'),
      ('蛰虫坯户', '蛰虫开始用细土封堵洞口。'),
      ('水始涸', '雨水减少，河湖水位下降。')],
     ['祭月：古时秋分祭月，后来逐渐演变为中秋赏月。',
      '竖蛋：秋分也玩立蛋，与春分同样取阴阳平衡之意。',
      '吃秋菜：岭南采野苋菜与鱼片同煮“秋汤”；2018 年起秋分也是中国农民丰收节。'],
     'shiyiwangyue', '中庭地白树栖鸦，冷露无声湿桂花。',
     '昼夜平分，秋收秋种，也分享丰收的喜悦。'),
    ('hanlu', '寒露', 'hán lù', '秋', '10月8—9日',
     '太阳到达黄经 195°。露水更凉，寒意渐生，菊花开放，秋色越走越深。',
     [('鸿雁来宾', '最后一批大雁南迁，如宾客到来。'),
      ('雀入大水为蛤', '古人见雀鸟减少、海边蛤蜊增多，误以为雀鸟化蛤。'),
      ('菊有黄华', '菊花开出黄色的花。')],
     ['登高赏菊：寒露前后秋高气爽，登高远望，赏菊饮酒。',
      '吃芝麻：芝麻酥、芝麻糖正当季，取润燥养阴之意。',
      '吃螃蟹：秋风起，蟹脚痒，寒露前后雌蟹膏黄丰腴。'],
     'yinjiujiusan', '采菊东篱下，悠然见南山。',
     '露水渐凉，菊黄蟹肥，秋天越走越深。'),
    ('shuangjiang', '霜降', 'shuāng jiàng', '秋', '10月23—24日',
     '太阳到达黄经 210°。秋季最后一个节气，初霜出现，草木黄落，天气明显转冷。',
     [('豺乃祭兽', '豺捕猎后先陈列猎物。'),
      ('草木黄落', '草木叶片变黄脱落。'),
      ('蛰虫咸俯', '蛰虫都伏入洞中准备越冬。')],
     ['吃柿子：霜降前后柿子熟透，寓意事事如意、御寒润燥。',
      '赏红叶：枫叶经霜变红，正是登高看山林的好时候。',
      '进补：北方有霜降吃牛肉、羊肉的习惯，南方也讲究喝暖汤。'],
     'shanxing', '停车坐爱枫林晚，霜叶红于二月花。',
     '霜叶红、草木黄，冬天的脚步到了门外。'),
    ('lidong', '立冬', 'lì dōng', '冬', '11月7—8日',
     '太阳到达黄经 225°。冬季开始，万物收藏，农事转入休整与积蓄。',
     [('水始冰', '水面开始结冰。'),
      ('地始冻', '土地开始冻结。'),
      ('雉入大水为蜃', '古人见雉鸡减少、海边蛤蜊变大，误以为雉鸡化成大蛤。')],
     ['吃饺子：北方立冬吃饺子，取“交子之时”的谐音，盼冬天平安。',
      '贺冬：古代立冬有祭祖、饮宴、拜贺长辈的习俗。',
      '补冬：南方用鸡鸭鱼肉炖汤进补，为寒冷季节储能。'],
     'ext-tang-062', '已讶衾枕冷，复见窗户明。',
     '水冰地冻，万物收藏，把能量留给来年。'),
    ('xiaoxue', '小雪', 'xiǎo xuě', '冬', '11月22—23日',
     '太阳到达黄经 240°。寒潮与降温增多，北方开始降雪，雪量还小，故称“小雪”。',
     [('虹藏不见', '气温降低，不再出现彩虹。'),
      ('天气上升地气下降', '阳气上升、阴气下降，天地之气不相交通。'),
      ('闭塞而成冬', '万物闭藏，冬天正式形成。')],
     ['腌腊肉：天冷干燥，适合腌肉、灌香肠，留到过年慢慢吃。',
      '晒鱼干：沿海渔民趁着海风晒鱼干，储存一冬的鲜味。',
      '吃糍粑：南方一些地方打糍粑、酿小雪酒，暖糯香甜。'],
     'xuemei', '梅须逊雪三分白，雪却输梅一段香。',
     '虹藏不见，寒意加深，腌菜腌肉备冬藏。'),
    ('daxue', '大雪', 'dà xuě', '冬', '12月6—8日',
     '太阳到达黄经 255°。气温更低，降雪范围扩大、雪量增多，仲冬时节正式开始。',
     [('鹖鴠不鸣', '寒号鸟感到严寒，不再鸣叫。'),
      ('虎始交', '老虎开始交配繁殖。'),
      ('荔挺出', '马蔺草感到阳气萌动而抽出新芽。')],
     ['腌肉：俗语说“小雪腌菜，大雪腌肉”，家家准备腊味年货。',
      '喝红薯粥：天寒地冻，一碗热腾腾的红薯粥暖胃又暖心。',
      '赏雪：文人雅士踏雪寻梅、围炉煮茶；北方也有玩雪、堆雪人的乐趣。'],
     'baixuege', '忽如一夜春风来，千树万树梨花开。',
     '雪落山河，鹖鴠不鸣，天地一片安静的白。'),
    ('dongzhi', '冬至', 'dōng zhì', '冬', '12月21—23日',
     '太阳到达黄经 270°。北半球白昼最短，此后白昼渐长，进入“数九寒天”。',
     [('蚯蚓结', '土中蚯蚓蜷缩成团。'),
      ('麋角解', '麋鹿的角开始脱落。'),
      ('水泉动', '地下水受阳气萌动而开始流动。')],
     ['吃饺子：北方冬至吃饺子，传说可防冻耳。',
      '吃汤圆：南方冬至搓汤圆，取团圆、添岁之意。',
      '数九：从冬至起画“九九消寒图”，一天数一笔，数到春暖花开。'],
     'cibeigushanxia', '海日生残夜，江春入旧年。',
     '白昼最短，一阳初生，数着九儿等春天。'),
    ('xiaohan', '小寒', 'xiǎo hán', '冬', '1月5—7日',
     '太阳到达黄经 285°。天气寒冷，进入一年中最冷的时段之一，梅花凌寒开放。',
     [('雁北乡', '大雁感受到阳气，开始向北迁移。'),
      ('鹊始巢', '喜鹊开始筑巢。'),
      ('雉始雊', '雉鸡开始鸣叫求偶。')],
     ['吃腊八粥：小寒前后常逢腊八，用豆米干果熬一锅热粥。',
      '吃菜饭：南京小寒有吃青菜腊肉菜饭的习俗。',
      '探梅备年：踏雪寻梅，同时开始写春联、备年货。'],
     'meihua', '墙角数枝梅，凌寒独自开。',
     '小寒大冷，梅花凌寒，腊八粥里闻年味。'),
    ('dahan', '大寒', 'dà hán', '冬', '1月20—21日',
     '太阳到达黄经 300°。二十四节气最后一个，寒意最重，也预示新春将近、新一轮循环将启。',
     [('鸡乳', '母鸡开始孵小鸡。'),
      ('征鸟厉疾', '鹰隼等猛禽更加迅疾地捕猎。'),
      ('水泽腹坚', '河湖水面到中央都结了厚冰。')],
     ['尾牙祭：旧时商家设宴犒劳一年辛劳，迎接年节。',
      '扫尘：大寒前后扫房、洗被、贴窗花，除旧布新。',
      '吃糯米饭：南方大寒吃八宝糯米饭或腊味饭，暖身御寒。'],
     'jiangxue', '千山鸟飞绝，万径人踪灭。',
     '一年最后的寒气，坚冰深处春水生，年味渐浓。'),
]

SEASONS = ['春', '夏', '秋', '冬']
SOURCE = '自产：节气释义、三候说明、习俗与记忆句由本仓编辑撰写；三候名目参《月令七十二候集解》（元·吴澄，公版）；诗词取自库内 data/poems.json'
COPYRIGHT = '自产文字 CC BY 4.0；三候名目与古诗文为公版（public-domain）'
VERIFY = '三候名目与《月令七十二候集解》通行本核对；引诗逐句比对 data/poems.json 原文（程序校验）；每批 24 条全量人工复核'


def die(msg):
    print('[jieqi] ERROR: ' + msg, file=sys.stderr)
    sys.exit(1)


def load_poems():
    if not POEMS.exists():
        die('缺 data/poems.json：先跑内容仓构建（npm run build）')
    return {p.get('id'): p for p in json.loads(POEMS.read_text(encoding='utf-8')).get('poems') or []}


def load_items(poems):
    problems = []
    items, seen_id, seen_name, seen_poem = [], set(), set(), set()
    for i, row in enumerate(J, 1):
        slug, name, pinyin, season, date, summary, sanhou, customs, pid, quote, memory = row
        problems += [] if (len(row) == 11) else ['%s 字段数不是 11' % name]
        if slug in seen_id:
            problems.append('id 重复：' + slug)
        if name in seen_name:
            problems.append('名称重复：' + name)
        if pid in seen_poem:
            problems.append('引诗重复：' + name + ' → ' + pid)
        seen_id.add(slug); seen_name.add(name); seen_poem.add(pid)
        items.append({
            'id': slug, 'order': i, 'name': name, 'pinyin': pinyin, 'season': season, 'date': date,
            'summary': summary,
            'sanhou': [{'name': a, 'note': b} for a, b in sanhou],
            'customs': list(customs),
            'poem': {'id': pid, 'quote': quote},
            'memory': memory,
            'source': SOURCE, 'copyright': COPYRIGHT,
            'license': 'cc-by-4.0（自产文字）+ public-domain（古诗文）',
            'verification': VERIFY,
        })
    return items, problems


def item_problems(items, poems):
    probs = []
    expected = ['立春', '雨水', '惊蛰', '春分', '清明', '谷雨', '立夏', '小满', '芒种', '夏至', '小暑', '大暑',
                '立秋', '处暑', '白露', '秋分', '寒露', '霜降', '立冬', '小雪', '大雪', '冬至', '小寒', '大寒']
    if len(items) != 24:
        probs.append('条目数 %d ≠ 24' % len(items))
    if [it.get('name') for it in items] != expected:
        probs.append('二十四节气名称或顺序不对')
    ids = [it.get('id') for it in items]
    if len(set(ids)) != len(ids):
        probs.append('id 有重复')
    if [it.get('order') for it in items] != list(range(1, len(items) + 1)):
        probs.append('order 必须从 1 连续编号')
    for season in SEASONS:
        if sum(1 for it in items if it.get('season') == season) != 6:
            probs.append('%s 季不是 6 个节气' % season)
    poem_ids = [((it.get('poem') or {}).get('id')) for it in items]
    if len(set(poem_ids)) != len(poem_ids):
        probs.append('引诗篇目有重复')
    for it in items:
        name = it.get('name') or it.get('id') or '?'
        for key in ('id', 'name', 'pinyin', 'season', 'date', 'summary', 'memory',
                    'source', 'copyright', 'license', 'verification'):
            if not str(it.get(key) or '').strip():
                probs.append('%s 缺 %s' % (name, key))
        if len(it.get('summary') or '') < 20:
            probs.append('%s 简介过短' % name)
        if it.get('season') not in SEASONS:
            probs.append('%s 季节值不合法' % name)
        if not re.match(r'^\d{1,2}月\d{1,2}—\d{1,2}日$', it.get('date') or ''):
            probs.append('%s 日期格式不对' % name)
        sanhou = it.get('sanhou') or []
        if len(sanhou) != 3:
            probs.append('%s 三候不是 3 条' % name)
        for h in sanhou:
            if not (h.get('name') or '').strip() or len(h.get('note') or '') < 6:
                probs.append('%s 三候名目或说明不全' % name)
        customs = it.get('customs') or []
        if len(customs) < 3:
            probs.append('%s 习俗少于 3 条' % name)
        for c in customs:
            if len(c or '') < 10:
                probs.append('%s 习俗说明过短' % name)
                break
        p = it.get('poem') or {}
        src = poems.get(p.get('id'))
        if not src:
            probs.append('%s 引诗不在库内：%s' % (name, p.get('id')))
            continue
        if not p.get('quote') or len(p.get('quote')) < 8:
            probs.append('%s 引诗为空或过短' % name)
        else:
            joined = ''.join(src.get('linesPunct') or []) + ''.join(src.get('lines') or [])
            if p.get('quote') not in joined:
                probs.append('%s 引诗与库内原文不一致：%s' % (name, p.get('quote')))
        for field in ('title', 'author', 'dynasty'):
            if not src.get(field):
                probs.append('%s 引诗 %s 缺 %s' % (name, p.get('id'), field))
    return probs


def detail_items(items, poems):
    """补全引诗元数据（标题/作者/朝代/站内链接），供 JSON 与站点共用。"""
    out = []
    for it in items:
        it = json.loads(json.dumps(it, ensure_ascii=False))
        src = poems.get((it.get('poem') or {}).get('id')) or {}
        it['poem'].update({
            'title': src.get('title') or '',
            'author': src.get('author') or '',
            'dynasty': src.get('dynasty') or '',
            'path': str(src.get('_path') or '').replace('.md', ''),
        })
        out.append(it)
    return out


def md_text(it):
    L = ['---', 'id: ' + it['id'], 'title: ' + it['name'], 'order: %d' % it['order'],
         'season: ' + it['season'], 'license: cc-by-4.0', '---', '',
         '# ' + it['name'], '',
         '> 二十四节气 · %s · 第 %d 个节气 · %s · %s' % (it['season'], it['order'], it['pinyin'], it['date']), '',
         '## 节气', '', it['summary'], '',
         '## 三候', '']
    for h in it['sanhou']:
        L.append('- **%s**：%s' % (h['name'], h['note']))
    L += ['', '## 习俗', '']
    for c in it['customs']:
        L.append('- ' + c)
    p = it['poem']
    L += ['', '## 诗词', '', '> ' + p['quote'], '>', '> —— %s · %s《%s》' % (p['dynasty'], p['author'], p['title']), '',
          '## 一句话记忆', '', it['memory'], '']
    return '\n'.join(L)


def payload(items):
    counts = {s: sum(1 for x in items if x.get('season') == s) for s in SEASONS}
    return json.dumps({'count': len(items), 'seasons': counts, 'items': items},
                      ensure_ascii=False, indent=1) + '\n'


def sums(items):
    return json.dumps({x['id']: hashlib.sha256(json.dumps(x, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:16]
                       for x in items}, ensure_ascii=False, indent=1) + '\n'


def build():
    poems = load_poems()
    raw, probs = load_items(poems)
    probs += item_problems(raw, poems)
    if probs:
        for p in probs[:12]:
            print('[jieqi] BUILD FAIL: ' + p)
        die('二十四节气校验失败 %d 处' % len(probs))
    items = detail_items(raw, poems)
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True, exist_ok=True)
    for it in items:
        (OUT / (it['name'] + '.md')).write_text(md_text(it), encoding='utf-8')
    DATA.write_text(payload(items), encoding='utf-8')
    SUMS.write_text(sums(items), encoding='utf-8')
    print('[jieqi] %d 篇 → %s + %s' % (len(items), OUT.relative_to(ROOT), DATA.relative_to(ROOT)))


def check():
    poems = load_poems()
    raw, probs = load_items(poems)
    probs += item_problems(raw, poems)
    if probs:
        for p in probs[:12]:
            print('[jieqi] CHECK FAIL: ' + p)
        die('二十四节气校验失败 %d 处' % len(probs))
    items = detail_items(raw, poems)
    if not DATA.exists() or DATA.read_text(encoding='utf-8') != payload(items):
        probs.append('data/jieqi.json 与当场构建不一致')
    if not SUMS.exists() or SUMS.read_text(encoding='utf-8') != sums(items):
        probs.append('data/jieqi-checksums.json 与当场构建不一致')
    files = sorted(OUT.glob('*.md')) if OUT.exists() else []
    if len(files) != len(items):
        probs.append('文件数 %d ≠ 条目 %d' % (len(files), len(items)))
    for it in items:
        f = OUT / (it['name'] + '.md')
        if not f.exists() or f.read_text(encoding='utf-8') != md_text(it):
            probs.append('%s 文件缺失或与当场生成不一致' % it['name'])
    if probs:
        for p in probs[:12]:
            print('[jieqi] CHECK FAIL: ' + p)
        die('二十四节气校验失败 %d 处' % len(probs))
    print('[jieqi] --check 通过：24 篇（四季各 6），三候/习俗/库内诗词/一句话记忆与出处字段齐备，产物一致')


def selftest():
    poems = load_poems()
    raw, _ = load_items(poems)
    base = detail_items(raw, poems)
    if item_problems(base, poems):
        die('selftest 基线应通过：%r' % item_problems(base, poems)[:3])
    def clone():
        return json.loads(json.dumps(base, ensure_ascii=False))
    bad = []
    cases = [
        ('少一个节气', lambda a: a.pop()),
        ('重复 id', lambda a: a[1].__setitem__('id', a[0]['id'])),
        ('三候少一条', lambda a: a[0]['sanhou'].pop()),
        ('习俗少于三条', lambda a: a[0]['customs'].__delitem__(slice(2, None))),
        ('引诗不在库内', lambda a: a[0]['poem'].__setitem__('id', 'no-such-poem')),
        ('引诗原文不一致', lambda a: a[0]['poem'].__setitem__('quote', '随便编造一句不在库里的诗。')),
        ('缺 verification', lambda a: a[0].__setitem__('verification', '')),
        ('顺序错位', lambda a: a[0].__setitem__('order', 99)),
        ('一句话记忆为空', lambda a: a[0].__setitem__('memory', '')),
        ('季节配额错', lambda a: a[0].__setitem__('season', '秋')),
        ('简介过短', lambda a: a[0].__setitem__('summary', '太少')),
    ]
    for label, mutate in cases:
        a = clone(); mutate(a)
        if not item_problems(a, poems):
            bad.append(label)
    if bad:
        die('selftest 失败，未抓住：%s' % '、'.join(bad))
    print('[jieqi] selftest 通过：%d 个坏例子全部抓住（配额/唯一/三候/习俗/引诗原文/出处/记忆句）' % len(cases))
    return 0


if __name__ == '__main__':
    if '--selftest' in sys.argv:
        sys.exit(selftest())
    elif '--check' in sys.argv:
        check()
    else:
        build()