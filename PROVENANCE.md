# 来源与版权台账

本文件是全仓内容的**版权台账**。每一篇的详细来源同时记录在该篇的
frontmatter `source` 字段中；本表为汇总视图，由 `tools/validate.py`
与 `poems/` 内容交叉校验。

## 版权状态总览

| 类别 | 篇数 | 版权状态 | 依据 | 许可 |
|---|---|---|---|---|
| 古诗文原文（有确切卒年证据） | 678 | 公有领域 | 作者卒年 ≤ 当前年 − 50，逐篇记 `authorDied` | 自由使用 |
| 作者不详或生卒待考（按年代上限判定） | 122 | 公有领域 | 成书/年代上限 `authorEraEnd`，逐篇可核 | 自由使用 |
| 注释 | 800 | 我方原创 | 自行撰写，不摘抄商业站 | CC BY 4.0 |
| 译文 / 赏析 | 313 | 我方原创 | 自行撰写，不摘抄商业站 | CC BY 4.0 |
| 选篇编排（取舍与顺序） | — | 我方原创 | — | CC BY 4.0 |
| 义教课标附录 1 清单（S1） | 135 | 政府文件 | 教育部公开发布 | 整理版我方版权 |
| 高中课标背诵推荐篇目（S1b） | 72 | 政府文件 | 教育部公开发布 | 整理版我方版权 |
| 仍在保护期内的现当代作品 | 0 收录 | 受保护 | 卒年 > 当前年 − 50 | 不收录，登记在 `pending/` |

**这条不是文档说法，是脚本在跑的规则**：`tools/validate.py` 第 8 项逐篇核验卒年，
不满足即构建失败；`--selftest` 用一个 1999 年卒的假作者验证它真的会拦。

> 2026-10-06 更正：本表此前把秋瑾《满江红·小住京华》列为「保护期内」，
> 又把「作者殁逾百年」当作依据。两处都不成立——秋瑾 1907 年逝世，按 50 年规则
> 1957 年底即已届满，属公有领域；而「逾百年」这种说法没法逐篇核验。
> 现在依据统一成一条：作者卒年 + 50 年保护期。详见 `pending/INDEX.md`。

## 来源代号

见 [docs/sources.md](docs/sources.md) 的完整说明。

| 代号 | 来源 | 许可 | 用途 |
|---|---|---|---|
| S1 | 义务教育语文课程标准（2022年版）附录1 | 政府文件 | 定 135 篇义务教育框架 |
| S1b | 普通高中语文课程标准（2017年版2020年修订）附录 | 政府文件 | 定 72 篇高中背诵推荐篇目 |
| S2 | 人民教育出版社官网统编教材目录 | 版权 | 仅取册次元数据 |
| S3 | chinese-poetry | **MIT** | 原文字句初稿 |
| S4 | chinese-poetry-npm | MIT | 分片 JSON 取用 |
| S5 | 古诗文网等商业站 | 版权 | 仅比对用字，不复制 |
| S6 | 各地教研整理清单 | 商业 | 仅交叉验证 |
| S7 | 中考真题（2024–2025） | — | 标注高频度 |
| S8 | Unicode Unihan `kMandarin` | Unicode License | 站点注音底表（3,735 字） |
| S9 | 识典古籍、维基文库、ctext 等 | 公版/站内许可 | 异文与用字核对，不复制注释译文 |
| S10 | 统编教材及公开课标篇目页 | 版权/公开信息 | 仅用于册次、背诵范围与篇目事实核对 |
| S11 | tongwentang/tongwen-dict | MIT | 繁简转换表（经中间仓转出） |
| S12 | 自撰扩增与编辑内容（注释、译文、赏析、选篇） | 我方原创 | CC BY 4.0 |

## 用字校订记录

以人教社统编教材为**用字准绳**。以下为已知的易错字，记录备查：

| 篇目 | 教材用字 | 常见误用 | 说明 |
|---|---|---|---|
| 小池 | 树**阴**照水 | 树荫 | 2017 年教材修订后统一为「树阴」 |
| 元日 | 曈**曈**日 | 瞳瞳 | 「曈」为日字旁，指太阳初升 |
| 六月二十七日望湖楼醉书 | 淡妆 | 浓妆 | 不同版本有异，教材用「淡妆」 |
| 咏柳 | 碧玉妆成 | 妆成一树高 | 语序以教材为准 |

> 发现新的用字差异时，请更新本表并在对应篇目的 frontmatter
> `source.verified_by` 中记录校订者。

## 逐篇台账

以前这张表是空的，却写着「由 validate.py 校验完整性」——空表校验空表，
比没有检查更危险。现在它从 `data/poems.json` 生成，改篇目就重新生成。

<!-- 逐篇台账：由 tools/gen-provenance.py 生成，勿手改 -->

> 本表由 `tools/gen-provenance.py` 从 `data/poems.json` 生成，共 800 篇。
> 改篇目后跑 `python tools/gen-provenance.py` 重新生成，不要手改这张表。
> 「公有领域证据」一列就是 `validate.py` 第 8 项核验的那个年份。

| id | 篇目 | 作者 | 朝代 | 公有领域证据 | 原文版权 | 来源 | 体裁 | 学段 · 册次 |
|---|---|---|---|---|---|---|---|---|
| lunyu12-cz | 《论语》十二章 | 佚名 | 先秦 | 年代上限 1900 | public-domain | S9+S1+S2+S10 | 文言 | 初中 · 七年级上册 |
| shiyiyuesirifengyudazuo | 十一月四日风雨大作 | 陆游 | 宋 | 卒 1210 | public-domain | S10+S9+S3 | 七言 | 初中 · 七年级上册课外诵读 |
| maiyouweng | 卖油翁 | 欧阳修 | 宋 | 卒 1072 | public-domain | S10+S9+S3 | 文言 | 初中 · 七年级下册 |
| yongxue | 咏雪 | 刘义庆 | 南朝宋 | 卒 444 | public-domain | S10+S9+S3 | 文言 | 初中 · 七年级上册 |
| yeshangshouxiangchengwendi | 夜上受降城闻笛 | 李益 | 唐 | 卒 829 | public-domain | S10+S9+S3 | 七言 | 初中 · 七年级上册课外诵读 |
| yeyujibei | 夜雨寄北 | 李商隐 | 唐 | 卒 858 | public-domain | S3+S1+S2 | 七言 | 初中 · 七年级上册 |
| tianjingsha-qiusi | 天净沙 | 马致远 | 元 | 卒 1321 | public-domain | S3+S1+S2 | 曲 | 初中 · 七年级上册 |
| sunquananquanxue | 孙权劝学 | 司马光 | 宋 | 卒 1086 | public-domain | S10+S9+S3 | 文言 | 初中 · 七年级下册 |
| shanpoyang | 山坡羊 | 张养浩 | 元 | 卒 1329 | public-domain | S3+S1+S2 | 曲 | 初中 · 九年级下册 |
| emeishanyuege | 峨眉山月歌 | 李白 | 唐 | 卒 762 | public-domain | S10+S9+S3 | 七言 | 初中 · 七年级上册课外诵读 |
| jihai-jimao | 己亥杂诗 | 龚自珍 | 清 | 卒 1841 | public-domain | S3+S1+S2 | 七言 | 初中 · 七年级下册 |
| wuti | 无题 | 李商隐 | 唐 | 卒 858 | public-domain | S3+S1+S2 | 七言 | 初中 · 九年级上册 |
| chunyeluocheng | 春夜洛城闻笛 | 李白 | 唐 | 卒 762 | public-domain | S3+S1+S2 | 七言 | 初中 · 七年级下册课外诵读 |
| wanchun | 晚春 | 韩愈 | 唐 | 卒 824 | public-domain | S3+S1+S2 | 七言 | 初中 · 七年级下册课外诵读 |
| wangyue | 望岳 | 杜甫 | 唐 | 卒 770 | public-domain | S3+S1+S2 | 五言 | 初中 · 七年级下册 |
| mulanci | 木兰辞 | 佚名 | 北朝 | 年代上限 1900 | public-domain | S3+S1+S2 | 乐府 | 初中 · 七年级下册 |
| qirenyoutian | 杞人忧天 | 佚名 | 先秦 | 年代上限 1900 | public-domain | S10+S9+S3 | 文言 | 初中 · 七年级上册 |
| cibeigushanxia | 次北固山下 | 王湾 | 唐 | 卒 751 | public-domain | S3+S1+S2 | 五言 | 初中 · 七年级上册 |
| shuidiaogetou | 水调歌头 | 苏轼 | 宋 | 卒 1101 | public-domain | S3+S1+S2 | 词 | 初中 · 九年级上册 |
| jiangnanfengligunian | 江南逢李龟年 | 杜甫 | 唐 | 卒 770 | public-domain | S10+S9+S3 | 七言 | 初中 · 七年级上册课外诵读 |
| boqinhuai | 泊秦淮 | 杜牧 | 唐 | 卒 852 | public-domain | S3+S1+S2 | 七言 | 初中 · 七年级下册 |
| huoban | 活板 | 沈括 | 宋 | 卒 1097 | public-domain | S10+S9+S3 | 文言 | 初中 · 七年级下册 |
| youshanxincun | 游山西村 | 陆游 | 宋 | 卒 1210 | public-domain | S3+S1+S2 | 七言 | 初中 · 七年级下册 |
| tongguan | 潼关 | 谭嗣同 | 清 | 卒 1898 | public-domain | S10+S9+S3 | 七言 | 初中 · 七年级上册课外诵读 |
| ailianshuo | 爱莲说 | 周敦颐 | 宋 | 卒 1073 | public-domain | S3+S1+S2 | 文言 | 初中 · 七年级下册 |
| lang | 狼 | 蒲松龄 | 清 | 卒 1715 | public-domain | S10+S9+S3 | 文言 | 初中 · 七年级上册 |
| dengyouzhoutai | 登幽州台歌 | 陈子昂 | 唐 | 卒 702 | public-domain | S3+S1+S2 | 杂言 | 初中 · 七年级下册 |
| dengfeilaifeng | 登飞来峰 | 王安石 | 宋 | 卒 1086 | public-domain | S3+S1+S2 | 七言 | 初中 · 七年级下册 |
| xiangjianhuan | 相见欢 | 李煜 | 南唐 | 卒 978 | public-domain | S3+S1+S2 | 词 | 初中 · 九年级上册 |
| qiuci | 秋词 | 刘禹锡 | 唐 | 卒 842 | public-domain | S10+S9+S3 | 七言 | 初中 · 七年级上册课外诵读 |
| chuanjingdeyiren | 穿井得一人 | 佚名 | 战国 | 年代上限 1900 | public-domain | S10+S9+S3 | 文言 | 初中 · 七年级上册 |
| zhuliguan | 竹里馆 | 王维 | 唐 | 卒 761 | public-domain | S3+S1+S2 | 五言 | 初中 · 七年级下册课外诵读 |
| yueke | 约客 | 赵师秀 | 宋 | 卒 1220 | public-domain | S10+S9+S3 | 七言 | 初中 · 七年级下册课外诵读 |
| xingjunjiuri | 行军九日思长安故园 | 岑参 | 唐 | 卒 770 | public-domain | S10+S9+S3 | 五言 | 初中 · 七年级上册课外诵读 |
| xinglunan | 行路难 | 李白 | 唐 | 卒 762 | public-domain | S3+S1+S2 | 杂言 | 初中 · 九年级上册 |
| guancanghai | 观沧海 | 曹操 | 汉 | 卒 220 | public-domain | S3+S1+S2 | 乐府 | 初中 · 七年级上册 |
| jiezishu | 诫子书 | 诸葛亮 | 三国 | 卒 234 | public-domain | S10+S9+S3 | 文言 | 初中 · 七年级上册 |
| jiasheng | 贾生 | 李商隐 | 唐 | 卒 858 | public-domain | S10+S9+S3 | 七言 | 初中 · 七年级下册课外诵读 |
| guosongyuan | 过松源晨炊漆公店 | 杨万里 | 宋 | 卒 1206 | public-domain | S10+S9+S3 | 七言 | 初中 · 七年级下册课外诵读 |
| guolingyang | 过零丁洋 | 文天祥 | 宋 | 卒 1283 | public-domain | S3+S1+S2 | 七言 | 初中 · 九年级下册 |
| fengrujinshi | 逢入京使 | 岑参 | 唐 | 卒 770 | public-domain | S3+S1+S2 | 七言 | 初中 · 七年级下册课外诵读 |
| wenwangchangling | 闻王昌龄左迁龙标遥有此寄 | 李白 | 唐 | 卒 762 | public-domain | S3+S1+S2 | 七言 | 初中 · 七年级上册 |
| chentaiqiyuyouqixing | 陈太丘与友期行 | 刘义庆 | 南朝宋 | 卒 444 | public-domain | S10+S9+S3 | 文言 | 初中 · 七年级上册 |
| loushiming | 陋室铭 | 刘禹锡 | 唐 | 卒 842 | public-domain | S3+S1+S2 | 文言 | 初中 · 七年级下册 |
| sanxia | 三峡 | 郦道元 | 北魏 | 卒 527 | public-domain | S3+S1+S2 | 文言 | 初中 · 八年级上册 |
| yuzhusianshu | 与朱元思书 | 吴均 | 南朝 | 卒 520 | public-domain | S3+S1+S2 | 文言 | 初中 · 八年级上册 |
| shizhuisai | 使至塞上 | 王维 | 唐 | 卒 761 | public-domain | S3+S1+S2 | 五言 | 初中 · 八年级上册 |
| guanju | 关雎 | 佚名 | 先秦 | 年代上限 1900 | public-domain | S3+S1+S2 | 诗经 | 初中 · 八年级下册 |
| beimingyouyu | 北冥有鱼 | 庄子 | 战国 | 卒 公元前 286 | public-domain | S3+S1+S2 | 文言 | 初中 · 八年级下册 |
| maotanshangwu | 卖炭翁 | 白居易 | 唐 | 卒 846 | public-domain | S3+S1+S2 | 七言 | 初中 · 八年级下册 |
| bosuanzi-yongmei | 卜算子 | 陆游 | 宋 | 卒 1210 | public-domain | S10+S9+S3 | 词 | 初中 · 八年级下册课外诵读 |
| bosuanzi-huangzhou | 卜算子 | 苏轼 | 宋 | 卒 1101 | public-domain | S10+S9+S3 | 词 | 初中 · 八年级下册课外诵读 |
| zhouyafujunxiliu | 周亚夫军细柳 | 司马迁 | 西汉 | 卒 公元前 86 | public-domain | S10+S9+S3 | 文言 | 初中 · 八年级上册 |
| dadaozhixing | 大道之行也 | 佚名 | 先秦 | 年代上限 1900 | public-domain | S3+S1+S2 | 文言 | 初中 · 八年级下册 |
| rumengling | 如梦令 | 李清照 | 宋 | 卒 1155 | public-domain | S10+S9+S3 | 词 | 初中 · 八年级上册课外诵读 |
| zijin | 子衿 | 佚名 | 先秦 | 年代上限 1900 | public-domain | S3+S1+S2 | 诗经 | 初中 · 八年级下册课外诵读 |
| xiaoshitan | 小石潭记 | 柳宗元 | 唐 | 卒 819 | public-domain | S3+S1+S2 | 文言 | 初中 · 八年级下册 |
| zhuangzihuizi | 庄子与惠子游于濠梁之上 | 庄子 | 战国 | 卒 公元前 286 | public-domain | S10+S9+S3 | 文言 | 初中 · 八年级下册 |
| tingzhongyouqishu | 庭中有奇树 | 佚名 | 汉 | 年代上限 1900 | public-domain | S10+S9+S3 | 古诗 | 初中 · 八年级上册课外诵读 |
| shiwei | 式微 | 佚名 | 先秦 | 年代上限 1900 | public-domain | S3+S1+S2 | 诗经 | 初中 · 八年级下册课外诵读 |
| dedaoduozhu | 得道多助，失道寡助 | 孟子 | 战国 | 卒 公元前 289 | public-domain | S10+S9+S3 | 文言 | 初中 · 八年级上册 |
| yugongyishan | 愚公移山 | 佚名 | 先秦 | 年代上限 1900 | public-domain | S10+S9+S3 | 文言 | 初中 · 八年级上册 |
| chunwang | 春望 | 杜甫 | 唐 | 卒 770 | public-domain | S3+S1+S2 | 五言 | 初中 · 八年级上册 |
| wangdongtinghuzengzhangchengxiang | 望洞庭湖赠张丞相 | 孟浩然 | 唐 | 卒 740 | public-domain | S10+S9+S3 | 五言 | 初中 · 八年级下册课外诵读 |
| hezhouji | 核舟记 | 魏学洢 | 明 | 卒 1625 | public-domain | S10+S9+S3 | 文言 | 初中 · 八年级下册 |
| taohuayuanji | 桃花源记 | 陶潜 | 晋 | 卒 427 | public-domain | S3+S1+S2 | 文言 | 初中 · 八年级下册 |
| liangfuxing | 梁甫行 | 曹植 | 汉 | 卒 232 | public-domain | S10+S9+S3 | 五言 | 初中 · 八年级上册课外诵读 |
| huanxisha-yanque | 浣溪沙 | 晏殊 | 宋 | 卒 1055 | public-domain | S3+S1+S2 | 词 | 初中 · 八年级上册 |
| yujiaao-tianjie | 渔家傲 | 李清照 | 宋 | 卒 1155 | public-domain | S1+S2+S9 | 词 | 初中 · 八年级上册课外诵读 |
| dujingmensongbie | 渡荆门送别 | 李白 | 唐 | 卒 762 | public-domain | S10+S9+S3 | 五言 | 初中 · 八年级上册课外诵读 |
| shihaoli | 石壕吏 | 杜甫 | 唐 | 卒 770 | public-domain | S3+S1+S2 | 文言 | 初中 · 八年级下册 |
| daxiezhongshu | 答谢中书书 | 陶弘景 | 南朝 | 卒 536 | public-domain | S3+S1+S2 | 文言 | 初中 · 八年级上册 |
| maowu | 茅屋为秋风所破歌 | 杜甫 | 唐 | 卒 770 | public-domain | S3+S1+S2 | 杂言 | 初中 · 八年级下册 |
| jianjia | 蒹葭 | 佚名 | 先秦 | 年代上限 1900 | public-domain | S3+S1+S2 | 诗经 | 初中 · 八年级下册 |
| suoyoujiayao | 虽有嘉肴 | 佚名 | 先秦 | 年代上限 1900 | public-domain | S3+S1+S2 | 文言 | 初中 · 八年级下册 |
| jichengtiansi | 记承天寺夜游 | 苏轼 | 宋 | 卒 1101 | public-domain | S3+S1+S2 | 文言 | 初中 · 八年级上册 |
| zengcongdi | 赠从弟 | 刘桢 | 汉 | 卒 217 | public-domain | S10+S9+S3 | 五言 | 初中 · 八年级上册课外诵读 |
| chibi-du | 赤壁 | 杜牧 | 唐 | 卒 852 | public-domain | S3+S1+S2 | 七言 | 初中 · 八年级上册 |
| songyouren | 送友人 | 李白 | 唐 | 卒 762 | public-domain | S10+S9+S3 | 五言 | 初中 · 八年级下册课外诵读 |
| songshaoshu-wai | 送杜少府之任蜀州 | 王勃 | 唐 | 卒 676 | public-domain | S3+S1+S2 | 五言 | 初中 · 八年级下册课外诵读 |
| caisangzi | 采桑子 | 欧阳修 | 宋 | 卒 1072 | public-domain | S10+S9+S3 | 词 | 初中 · 八年级上册课外诵读 |
| yewang | 野望 | 王绩 | 唐 | 卒 644 | public-domain | S3+S1+S2 | 五言 | 初中 · 八年级上册课外诵读 |
| qiantanghuchunxing | 钱塘湖春行 | 白居易 | 唐 | 卒 846 | public-domain | S3+S1+S2 | 七言 | 初中 · 八年级上册 |
| yanmenshiweixing | 雁门太守行 | 李贺 | 唐 | 卒 816 | public-domain | S3+S1+S2 | 七言 | 初中 · 八年级上册 |
| tiboshansihouzhenyuan | 题破山寺后禅院 | 常建 | 唐 | 年代上限 780 | public-domain | S10+S9+S3 | 五言 | 初中 · 八年级下册课外诵读 |
| yinjiujiusan | 饮酒 | 陶潜 | 晋 | 卒 427 | public-domain | S3+S1+S2 | 五言 | 初中 · 八年级上册 |
| masuo | 马说 | 韩愈 | 唐 | 卒 824 | public-domain | S3+S1+S2 | 文言 | 初中 · 八年级下册 |
| huanghelou-cuiheng | 黄鹤楼 | 崔颢 | 唐 | 卒 754 | public-domain | S3+S1+S2 | 七言 | 初中 · 八年级上册 |
| guisuishou | 龟虽寿 | 曹操 | 汉 | 卒 220 | public-domain | S10+S9+S3 | 四言 | 初中 · 八年级上册课外诵读 |
| lvshi1 | 《吕氏春秋》一则 | 佚名 | 战国 | 年代上限 1900 | public-domain | S3+S1+S2 | 文言 | 初中 · 九年级下册 |
| mengzi3 | 《孟子》三则 | 孟子 | 战国 | 卒 公元前 289 | public-domain | S3+S1+S2 | 文言 | 初中 · 九年级下册 |
| zhuangzi1 | 《庄子》一则 | 庄子 | 战国 | 卒 公元前 286 | public-domain | S3+S1+S2 | 文言 | 初中 · 九年级下册 |
| liji1 | 《礼记》一则 | 佚名 | 先秦 | 年代上限 1900 | public-domain | S3+S1+S2 | 文言 | 初中 · 九年级下册 |
| chounuer-shuboshandaozhongbi | 丑奴儿 | 辛弃疾 | 宋 | 卒 1207 | public-domain | S10+S9+S3 | 词 | 初中 · 九年级上册课外诵读 |
| chushibiao | 出师表 | 诸葛亮 | 三国 | 卒 234 | public-domain | S3+S1+S2 | 文言 | 初中 · 九年级下册 |
| bieyunjian | 别云间 | 夏完淳 | 明 | 卒 1647 | public-domain | S10+S9+S3 | 五言 | 初中 · 九年级下册课外诵读 |
| shiwucongjunzheng | 十五从军征 | 佚名 | 汉 | 年代上限 220 | public-domain | S1+S2+S3 | 乐府 | 初中 · 九年级下册 |
| nangxiangzi | 南乡子 | 辛弃疾 | 宋 | 卒 1207 | public-domain | S3+S1+S2 | 词 | 初中 · 九年级下册 |
| nananjun | 南安军 | 文天祥 | 宋 | 卒 1283 | public-domain | S10+S9+S3 | 五言 | 初中 · 九年级下册课外诵读 |
| xianyangchengdonglou | 咸阳城东楼 | 许浑 | 唐 | 卒 858 | public-domain | S10+S9+S3 | 七言 | 初中 · 九年级上册课外诵读 |
| tangju | 唐雎不辱使命 | 佚名 | 战国 | 年代上限 1900 | public-domain | S10+S9+S3 | 文言 | 初中 · 九年级下册 |
| shangshanxiaoxing | 商山早行 | 温庭筠 | 唐 | 卒 866 | public-domain | S10+S9+S3 | 五言 | 初中 · 九年级上册课外诵读 |
| lishanhuaigu | 山坡羊 | 张养浩 | 元 | 卒 1329 | public-domain | S10+S9+S3 | 曲 | 初中 · 九年级下册 |
| yueyanglouji | 岳阳楼记 | 范仲淹 | 宋 | 卒 1052 | public-domain | S3+S1+S2 | 文言 | 初中 · 九年级上册 |
| zuoqianzhilanguanshizhisunxiang | 左迁至蓝关示侄孙湘 | 韩愈 | 唐 | 卒 824 | public-domain | S10+S9+S3 | 七言 | 初中 · 九年级上册课外诵读 |
| caoguilunzhan | 曹刿论战 | 左丘明 | 先秦 | 卒 公元前 422 | public-domain | S3+S1+S2 | 文言 | 初中 · 九年级下册 |
| yueyeyisheidi | 月夜忆舍弟 | 杜甫 | 唐 | 卒 770 | public-domain | S10+S9+S3 | 五言 | 初中 · 九年级上册课外诵读 |
| chaotianzi | 朝天子·咏喇叭 | 王磐 | 明 | 年代上限 1530 | public-domain | S3+S1b+S2 | 曲 | 初中 · 九年级下册 |
| jiangchengzi-laofeng | 江城子 | 苏轼 | 宋 | 卒 1101 | public-domain | S3+S1+S2 | 词 | 初中 · 九年级下册 |
| yujiaao-qiusi | 渔家傲 | 范仲淹 | 宋 | 卒 1052 | public-domain | S3+S1+S2 | 词 | 初中 · 九年级下册 |
| huxinting | 湖心亭看雪 | 张岱 | 明 | 卒 1679 | public-domain | S3+S1+S2 | 文言 | 初中 · 九年级上册 |
| manjianghong-xiaozhujinghua | 满江红 | 秋瑾 | 清 | 卒 1907 | public-domain | S1+S2+S9 | 词 | 初中 · 九年级下册 |
| baixuege | 白雪歌送武判官归京 | 岑参 | 唐 | 卒 770 | public-domain | S3+S1+S2 | 七言 | 初中 · 九年级下册 |
| pozhenzi | 破阵子 | 辛弃疾 | 宋 | 卒 1207 | public-domain | S3+S1+S2 | 词 | 初中 · 九年级下册 |
| xingxiangzi | 行香子 | 秦观 | 宋 | 卒 1100 | public-domain | S10+S9+S3 | 词 | 初中 · 九年级上册课外诵读 |
| songdongyang | 送东阳马生序 | 宋濂 | 明 | 卒 1381 | public-domain | S3+S1+S2 | 文言 | 初中 · 九年级下册 |
| zouji | 邹忌讽齐王纳谏 | 佚名 | 战国 | 年代上限 1900 | public-domain | S3+S1+S2 | 文言 | 初中 · 九年级下册 |
| choulitian | 酬乐天扬州初逢席上见赠 | 刘禹锡 | 唐 | 卒 842 | public-domain | S3+S1+S2 | 七言 | 初中 · 九年级上册 |
| zuigongtingji | 醉翁亭记 | 欧阳修 | 宋 | 卒 1072 | public-domain | S3+S1+S2 | 文言 | 初中 · 九年级上册 |
| changshaguojiayizhai | 长沙过贾谊宅 | 刘长卿 | 唐 | 卒 790 | public-domain | S10+S9+S3 | 七言 | 初中 · 九年级上册课外诵读 |
| chensheshijia | 陈涉世家 | 司马迁 | 西汉 | 卒 公元前 86 | public-domain | S10+S9+S3 | 文言 | 初中 · 九年级下册 |
| gulangyuexing | 古朗月行 | 李白 | 唐 | 卒 762 | public-domain | S3+S1+S2 | 五言 | 小学 · 一年级上册 |
| yonge | 咏鹅 | 骆宾王 | 唐 | 卒 684 | public-domain | S3+S1+S2 | 五言 | 小学 · 一年级上册 |
| xunyinzhe | 寻隐者不遇 | 贾岛 | 唐 | 卒 843 | public-domain | S3+S1+S2 | 五言 | 小学 · 一年级下册 |
| xiaochi | 小池 | 杨万里 | 宋 | 卒 1206 | public-domain | S3+S1+S2 | 七言 | 小学 · 一年级下册 |
| minnong2 | 悯农其二 | 李绅 | 唐 | 卒 846 | public-domain | S3+S1+S2 | 五言 | 小学 · 一年级上册 |
| chunxiao | 春晓 | 孟浩然 | 唐 | 卒 740 | public-domain | S3+S1+S2 | 五言 | 小学 · 一年级下册 |
| jiangnan | 江南 | 汉乐府 | 汉 | 年代上限 220 | public-domain | S3+S1+S2 | 杂言 | 小学 · 一年级上册 |
| chishang | 池上 | 白居易 | 唐 | 卒 846 | public-domain | S3+S1+S2 | 五言 | 小学 · 一年级下册 |
| hua | 画 | 佚名 | 唐 | 年代上限 1900 | public-domain | S3+S1+S2 | 五言 | 小学 · 一年级上册 |
| huaji | 画鸡 | 唐寅 | 明 | 卒 1524 | public-domain | S3+S1+S2 | 七言 | 小学 · 一年级下册 |
| xiangsi | 相思 | 王维 | 唐 | 卒 761 | public-domain | S3+S1+S2 | 五言 | 小学 · 一年级下册 |
| zengwanglun | 赠汪伦 | 李白 | 唐 | 卒 762 | public-domain | S3+S1+S2 | 七言 | 小学 · 一年级下册 |
| jingyesi | 静夜思 | 李白 | 唐 | 卒 762 | public-domain | S3+S1+S2 | 五言 | 小学 · 一年级下册 |
| feng | 风 | 李峤 | 唐 | 卒 719 | public-domain | S3+S1+S2 | 五言 | 小学 · 一年级上册 |
| yongliu | 咏柳 | 贺知章 | 唐 | 卒 744 | public-domain | S3+S1+S2 | 七言 | 小学 · 二年级下册 |
| yesushansi | 夜宿山寺 | 李白 | 唐 | 卒 762 | public-domain | S3+S1+S2 | 五言 | 小学 · 二年级上册 |
| xiaoerchuidiao | 小儿垂钓 | 胡令能 | 唐 | 卒 805 | public-domain | S3+S1+S2 | 七言 | 小学 · 二年级上册 |
| minnong1 | 悯农其一 | 李绅 | 唐 | 卒 846 | public-domain | S3+S1+S2 | 五言 | 小学 · 二年级下册 |
| chilege | 敕勒歌 | 北朝民歌 | 南北朝 | 年代上限 560 | public-domain | S3+S1+S2 | 杂言 | 小学 · 二年级上册 |
| jingcisi | 晓出净慈寺送林子方 | 杨万里 | 宋 | 卒 1206 | public-domain | S3+S1+S2 | 七言 | 小学 · 二年级下册 |
| wanglushanpubu | 望庐山瀑布 | 李白 | 唐 | 卒 762 | public-domain | S3+S1+S2 | 七言 | 小学 · 二年级上册 |
| cunju | 村居 | 高鼎 | 清 | 年代上限 1900 | public-domain | S3+S1+S2 | 七言 | 小学 · 二年级下册 |
| meihua | 梅花 | 王安石 | 宋 | 卒 1086 | public-domain | S3+S1+S2 | 五言 | 小学 · 二年级上册 |
| jiangxue | 江雪 | 柳宗元 | 唐 | 卒 819 | public-domain | S3+S1+S2 | 五言 | 小学 · 二年级上册 |
| dengguanquelou | 登鹳雀楼 | 王之涣 | 唐 | 卒 742 | public-domain | S3+S1+S2 | 五言 | 小学 · 二年级上册 |
| jueju-huangli | 绝句 | 杜甫 | 唐 | 卒 770 | public-domain | S3+S1+S2 | 七言 | 小学 · 二年级下册 |
| zhouyeshujian | 舟夜书所见 | 查慎行 | 清 | 卒 1721 | public-domain | S3+S1+S2 | 五言 | 小学 · 二年级下册 |
| guyuancao | 赋得古原草送别 | 白居易 | 唐 | 卒 846 | public-domain | S3+S1+S2 | 五言 | 小学 · 二年级下册 |
| sanqudaozhong | 三衢道中 | 曾几 | 宋 | 卒 1166 | public-domain | S3+S1+S2 | 七言 | 小学 · 三年级下册 |
| jiuyuejiuri | 九月九日忆山东兄弟 | 王维 | 唐 | 卒 761 | public-domain | S3+S1+S2 | 七言 | 小学 · 三年级下册 |
| yuanri | 元日 | 王安石 | 宋 | 卒 1086 | public-domain | S3+S1+S2 | 七言 | 小学 · 三年级下册 |
| yeshusuojian | 夜书所见 | 叶绍翁 | 宋 | 年代上限 1270 | public-domain | S3+S1+S2 | 七言 | 小学 · 三年级上册 |
| dalinsitaohua | 大林寺桃花 | 白居易 | 唐 | 卒 846 | public-domain | S3+S1+S2 | 七言 | 小学 · 三年级下册 |
| shanxing | 山行 | 杜牧 | 唐 | 卒 852 | public-domain | S3+S1+S2 | 七言 | 小学 · 三年级上册 |
| yijiangnan | 忆江南 | 白居易 | 唐 | 卒 846 | public-domain | S3+S1+S2 | 词 | 小学 · 三年级下册 |
| huichongchunjiang | 惠崇春江晚景 | 苏轼 | 宋 | 卒 1101 | public-domain | S3+S1+S2 | 七言 | 小学 · 三年级下册 |
| suojian | 所见 | 袁枚 | 清 | 卒 1797 | public-domain | S3+S1+S2 | 五言 | 小学 · 三年级上册 |
| zaofabaidicheng | 早发白帝城 | 李白 | 唐 | 卒 762 | public-domain | S3+S1+S2 | 七言 | 小学 · 三年级上册 |
| wangtianmenshan | 望天门山 | 李白 | 唐 | 卒 762 | public-domain | S3+S1+S2 | 七言 | 小学 · 三年级上册 |
| wangdongting | 望洞庭 | 刘禹锡 | 唐 | 卒 842 | public-domain | S3+S1+S2 | 七言 | 小学 · 三年级上册 |
| qingming | 清明 | 杜牧 | 唐 | 卒 852 | public-domain | S3+S1+S2 | 七言 | 小学 · 三年级下册 |
| chuzhouxijian | 滁州西涧 | 韦应物 | 唐 | 卒 792 | public-domain | S3+S1+S2 | 七言 | 小学 · 三年级下册 |
| jueju-chiri | 绝句 | 杜甫 | 唐 | 卒 770 | public-domain | S3+S1+S2 | 五言 | 小学 · 三年级下册 |
| zengliujingwen | 赠刘景文 | 苏轼 | 宋 | 卒 1101 | public-domain | S3+S1+S2 | 七言 | 小学 · 三年级上册 |
| cailianqu | 采莲曲 | 王昌龄 | 唐 | 卒 757 | public-domain | S3+S1+S2 | 七言 | 小学 · 三年级上册 |
| yinhushang | 饮湖上初晴后雨 | 苏轼 | 宋 | 卒 1101 | public-domain | S3+S1+S2 | 七言 | 小学 · 三年级上册 |
| liangzhouci-wanghan | 凉州词 | 王翰 | 唐 | 卒 726 | public-domain | S3+S1+S2 | 七言 | 小学 · 四年级上册 |
| chusai | 出塞 | 王昌龄 | 唐 | 卒 757 | public-domain | S3+S1+S2 | 七言 | 小学 · 四年级上册 |
| biedongda | 别董大 | 高适 | 唐 | 卒 765 | public-domain | S3+S1+S2 | 七言 | 小学 · 四年级上册 |
| sishitianyuan-25 | 四时田园杂兴 | 范成大 | 宋 | 卒 1193 | public-domain | S3+S1+S2 | 七言 | 小学 · 四年级下册 |
| saixiaqu | 塞下曲 | 卢纶 | 唐 | 卒 780 | public-domain | S3+S1+S2 | 五言 | 小学 · 四年级下册 |
| momei | 墨梅 | 王冕 | 元 | 卒 1359 | public-domain | S3+S1+S2 | 七言 | 小学 · 四年级下册 |
| xiarijueju | 夏日绝句 | 李清照 | 宋 | 卒 1155 | public-domain | S3+S1+S2 | 五言 | 小学 · 四年级上册 |
| change | 嫦娥 | 李商隐 | 唐 | 卒 858 | public-domain | S3+S1+S2 | 七言 | 小学 · 四年级上册 |
| suxinshi | 宿新市徐公店 | 杨万里 | 宋 | 卒 1206 | public-domain | S3+S1+S2 | 七言 | 小学 · 四年级下册 |
| mujiangyin | 暮江吟 | 白居易 | 唐 | 卒 846 | public-domain | S3+S1+S2 | 七言 | 小学 · 四年级上册 |
| jiangpan | 江畔独步寻花 | 杜甫 | 唐 | 卒 770 | public-domain | S3+S1+S2 | 七言 | 小学 · 四年级下册 |
| qingpingyue-cunju | 清平乐 | 辛弃疾 | 宋 | 卒 1207 | public-domain | S3+S1+S2 | 词 | 小学 · 四年级下册 |
| duzuojingting | 独坐敬亭山 | 李白 | 唐 | 卒 762 | public-domain | S3+S1+S2 | 五言 | 小学 · 四年级下册 |
| furonglou | 芙蓉楼送辛渐 | 王昌龄 | 唐 | 卒 757 | public-domain | S3+S1+S2 | 七言 | 小学 · 四年级下册 |
| feng-mi | 蜂 | 罗隐 | 唐 | 卒 909 | public-domain | S3+S1+S2 | 七言 | 小学 · 四年级下册 |
| xuemei | 雪梅 | 卢梅坡 | 宋 | 年代上限 1300 | public-domain | S3+S1+S2 | 七言 | 小学 · 四年级上册 |
| longpo | 题西林壁 | 苏轼 | 宋 | 卒 1101 | public-domain | S3+S1+S2 | 七言 | 小学 · 四年级上册 |
| luchai | 鹿柴 | 王维 | 唐 | 卒 761 | public-domain | S3+S1+S2 | 五言 | 小学 · 四年级上册 |
| qiqiao | 乞巧 | 林杰 | 唐 | 年代上限 900 | public-domain | S3+S1+S2 | 七言 | 小学 · 五年级上册 |
| xiangcunsiyue | 乡村四月 | 翁卷 | 宋 | 年代上限 1225 | public-domain | S3+S1+S2 | 七言 | 小学 · 五年级下册 |
| congjunxing | 从军行 | 王昌龄 | 唐 | 卒 757 | public-domain | S3+S1+S2 | 七言 | 小学 · 五年级下册 |
| liangzhouci-wangzhihuan | 凉州词 | 王之涣 | 唐 | 卒 742 | public-domain | S1+S2+S9 | 七言 | 小学 · 五年级下册 |
| sishitianyuan-31 | 四时田园杂兴 | 范成大 | 宋 | 卒 1193 | public-domain | S3+S1+S2 | 七言 | 小学 · 五年级下册 |
| shanjuqiuming | 山居秋暝 | 王维 | 唐 | 卒 761 | public-domain | S3+S1+S2 | 五言 | 小学 · 五年级上册 |
| jihai | 己亥杂诗 | 龚自珍 | 清 | 卒 1841 | public-domain | S3+S1+S2 | 七言 | 小学 · 五年级上册 |
| cunwan | 村晚 | 雷震 | 宋 | 年代上限 1300 | public-domain | S3+S1+S2 | 七言 | 小学 · 五年级下册 |
| fengqiaoyebo | 枫桥夜泊 | 张继 | 唐 | 年代上限 800 | public-domain | S3+S1+S2 | 七言 | 小学 · 五年级上册 |
| yugezi | 渔歌子 | 张志和 | 唐 | 卒 810 | public-domain | S3+S1+S2 | 词 | 小学 · 五年级上册 |
| youziyin | 游子吟 | 孟郊 | 唐 | 卒 814 | public-domain | S3+S1+S2 | 六言 | 小学 · 五年级下册 |
| shier | 示儿 | 陆游 | 宋 | 卒 1210 | public-domain | S3+S1+S2 | 七言 | 小学 · 五年级上册 |
| qiuyejiangxiao | 秋夜将晓出篱门迎凉有感 | 陆游 | 宋 | 卒 1210 | public-domain | S3+S1+S2 | 七言 | 小学 · 五年级下册 |
| zhizibing | 稚子弄冰 | 杨万里 | 宋 | 卒 1206 | public-domain | S3+S1+S2 | 七言 | 小学 · 五年级下册 |
| guanshu | 观书有感 | 朱熹 | 宋 | 卒 1200 | public-domain | S3+S1+S2 | 七言 | 小学 · 五年级上册 |
| changxiangsi | 长相思 | 纳兰性德 | 清 | 卒 1685 | public-domain | S3+S1+S2 | 词 | 小学 · 五年级上册 |
| wenguanjun | 闻官军收河南河北 | 杜甫 | 唐 | 卒 770 | public-domain | S3+S1+S2 | 七言 | 小学 · 五年级下册 |
| tilinandi | 题临安邸 | 林升 | 宋 | 年代上限 1300 | public-domain | S3+S1+S2 | 七言 | 小学 · 五年级上册 |
| niaomingjian | 鸟鸣涧 | 王维 | 唐 | 卒 761 | public-domain | S3+S1+S2 | 五言 | 小学 · 五年级下册 |
| huanghelou | 黄鹤楼送孟浩然之广陵 | 李白 | 唐 | 卒 762 | public-domain | S3+S1+S2 | 七言 | 小学 · 五年级下册 |
| shuhuyin | 书湖阴先生壁 | 王安石 | 宋 | 卒 1086 | public-domain | S3+S1+S2 | 七言 | 小学 · 六年级上册 |
| wanghulou | 六月二十七日望湖楼醉书 | 苏轼 | 宋 | 卒 1101 | public-domain | S3+S1+S2 | 七言 | 小学 · 六年级上册 |
| shiyiwangyue | 十五夜望月 | 王建 | 唐 | 卒 830 | public-domain | S3+S1+S2 | 七言 | 小学 · 六年级下册 |
| bosuanzi-song | 卜算子 | 王观 | 宋 | 年代上限 1150 | public-domain | S3+S1+S2 | 词 | 小学 · 六年级下册 |
| huixiangyoushu | 回乡偶书 | 贺知章 | 唐 | 卒 744 | public-domain | S3+S1+S2 | 七言 | 小学 · 六年级上册 |
| sujiandejiang | 宿建德江 | 孟浩然 | 唐 | 卒 740 | public-domain | S3+S1+S2 | 五言 | 小学 · 六年级上册 |
| hanshi | 寒食 | 韩翃 | 唐 | 卒 788 | public-domain | S3+S1+S2 | 七言 | 小学 · 六年级下册 |
| zaochun | 早春呈水部张十八员外 | 韩愈 | 唐 | 卒 824 | public-domain | S3+S1+S2 | 七言 | 小学 · 六年级下册 |
| chunyexiyu | 春夜喜雨 | 杜甫 | 唐 | 卒 770 | public-domain | S3+S1+S2 | 五言 | 小学 · 六年级下册 |
| chunri | 春日 | 朱熹 | 宋 | 卒 1200 | public-domain | S3+S1+S2 | 七言 | 小学 · 六年级上册 |
| jiangshangyuzhe | 江上渔者 | 范仲淹 | 宋 | 卒 1052 | public-domain | S3+S1+S2 | 五言 | 小学 · 六年级下册 |
| jiangnanchun | 江南春 | 杜牧 | 唐 | 卒 852 | public-domain | S3+S1+S2 | 七言 | 小学 · 六年级上册 |
| bochuanguazhou | 泊船瓜洲 | 王安石 | 宋 | 卒 1086 | public-domain | S3+S1+S2 | 七言 | 小学 · 六年级下册 |
| huanxisha-qishui | 浣溪沙 | 苏轼 | 宋 | 卒 1101 | public-domain | S3+S1+S2 | 词 | 小学 · 六年级下册 |
| langtaosha | 浪淘沙 | 刘禹锡 | 唐 | 卒 842 | public-domain | S3+S1+S2 | 词 | 小学 · 六年级上册 |
| youyuanbuzhi | 游园不值 | 叶绍翁 | 宋 | 年代上限 1270 | public-domain | S3+S1+S2 | 七言 | 小学 · 六年级下册 |
| shihuiyin | 石灰吟 | 于谦 | 明 | 卒 1457 | public-domain | S3+S1+S2 | 七言 | 小学 · 六年级下册 |
| zhushi | 竹石 | 郑燮 | 清 | 卒 1765 | public-domain | S3+S1+S2 | 七言 | 小学 · 六年级下册 |
| xijiangyue | 西江月 | 辛弃疾 | 宋 | 卒 1207 | public-domain | S3+S1+S2 | 词 | 小学 · 六年级上册 |
| guogurenzhuang | 过故人庄 | 孟浩然 | 唐 | 卒 740 | public-domain | S3+S1+S2 | 五言 | 小学 · 六年级上册 |
| tiaotiaoqianniuxing | 迢迢牵牛星 | 佚名 | 汉 | 年代上限 1900 | public-domain | S3+S1+S2 | 五言 | 小学 · 六年级下册 |
| songyuaner | 送元二使安西 | 王维 | 唐 | 卒 761 | public-domain | S3+S1+S2 | 七言 | 小学 · 六年级下册 |
| caiwei | 采薇 | 佚名 | 先秦 | 年代上限 1900 | public-domain | S3+S1+S2 | 四言 | 小学 · 六年级下册 |
| zengwang | 长歌行 | 汉乐府 | 汉 | 年代上限 220 | public-domain | S3+S1+S2 | 杂言 | 小学 · 六年级下册 |
| mashi | 马诗 | 李贺 | 唐 | 卒 816 | public-domain | S3+S1+S2 | 五言 | 小学 · 六年级下册 |
| ext-songci-023 | 一剪梅·红藕香残玉簟秋 | 李清照 | 宋 | 卒 1155 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci-040 | 一剪梅·舟过吴江 | 蒋捷 | 宋 | 卒 1305 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-hanwei-008 | 七哀诗三首·其一 | 王粲 | 汉魏六朝 | 卒 217 | public-domain | S9 | 五古 | 课外 · 汉魏六朝 |
| ext-hanwei-006 | 七步诗 | 曹植 | 汉魏六朝 | 卒 232 | public-domain | S9 | 五古 | 课外 · 汉魏六朝 |
| ext-tang-028 | 上元夜六首·其一 | 崔液 | 唐 | 年代上限 907 | public-domain | S9 | 七绝 | 课外 · 唐诗 |
| ext-hanwei-028 | 上邪 | 佚名 | 汉魏六朝 | 年代上限 581 | public-domain | S9 | 杂言 | 课外 · 汉魏六朝 |
| ext-tang2-219 | 下终南山过斛斯山人宿置酒 | 李白 | 唐 | 卒 762 | public-domain | S9 | 五言古诗 | 课外 · 唐诗 |
| ext-tang2-086 | 与诸子登岘山 | 孟浩然 | 唐 | 卒 740 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-tang2-200 | 与高适薛据慈恩寺浮图 | 岑参 | 唐 | 卒 770 | public-domain | S9 | 五言古诗 | 课外 · 唐诗 |
| ext-tang2-199 | 东郊 | 韦应物 | 唐 | 卒 792 | public-domain | S9 | 唐诗 | 课外 · 唐诗 |
| ext-songci2-035 | 两同心·伫立东风断魂 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci2-034 | 两同心·嫩脸修蛾淡匀 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci-036 | 临江仙·夜登小阁忆洛中旧游 | 陈与义 | 宋 | 卒 1138 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci-014 | 临江仙·夜饮东坡醒复醉 | 苏轼 | 宋 | 卒 1101 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci-010 | 临江仙·梦后楼台高锁 | 晏几道 | 宋 | 卒 1110 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-tang2-172 | 丹青引赠曹将军霸 | 杜甫 | 唐 | 卒 770 | public-domain | S9 | 七言古诗 | 课外 · 唐诗 |
| ext-tang2-014 | 为有 | 李商隐 | 唐 | 卒 858 | public-domain | S9 | 七言绝句 | 课外 · 唐诗 |
| ext-tang2-165 | 丽人行 | 杜甫 | 唐 | 卒 770 | public-domain | S9 | 乐府 | 课外 · 唐诗 |
| ext-tang-056 | 乌衣巷 | 刘禹锡 | 唐 | 卒 842 | public-domain | S9 | 七绝 | 课外 · 唐诗 |
| ext-tang-067 | 乐游原 | 李商隐 | 唐 | 卒 858 | public-domain | S9 | 五绝 | 课外 · 唐诗 |
| ext-tang2-078 | 九日登望仙台呈刘明府容 | 崔曙 | 唐 | 卒 739 | public-domain | S9 | 七言律诗 | 课外 · 唐诗 |
| ext-shijing-015 | 九歌·国殇 | 屈原 | 先秦 | 卒 公元前 278 | public-domain | S9 | 楚辞 | 课外 · 诗经楚辞 |
| ext-shijing-018 | 九歌·少司命 | 屈原 | 先秦 | 卒 公元前 278 | public-domain | S9 | 楚辞 | 课外 · 诗经楚辞 |
| ext-shijing-016 | 九歌·山鬼 | 屈原 | 先秦 | 卒 公元前 278 | public-domain | S9 | 楚辞 | 课外 · 诗经楚辞 |
| ext-shijing-017 | 九歌·湘夫人 | 屈原 | 先秦 | 卒 公元前 278 | public-domain | S9 | 楚辞 | 课外 · 诗经楚辞 |
| ext-shijing-019 | 九章·橘颂 | 屈原 | 先秦 | 卒 公元前 278 | public-domain | S9 | 楚辞 | 课外 · 诗经楚辞 |
| ext-tang2-205 | 书边事 | 张乔 | 唐 | 年代上限 907 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-tang-017 | 于易水送人 | 骆宾王 | 唐 | 卒 684 | public-domain | S9 | 五绝 | 课外 · 唐诗 |
| ext-tang2-066 | 云阳馆与韩绅宿别 | 司空曙 | 唐 | 年代上限 907 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-yuanqu-011 | 人月圆·山中书事 | 张可久 | 元 | 年代上限 1368 | public-domain | S9 | 曲 | 课外 · 元曲 |
| ext-shijing-009 | 伐檀 | 佚名 | 先秦 | 年代上限 公元前 476 | public-domain | S9 | 四言 | 课外 · 诗经楚辞 |
| ext-songci2-044 | 传花枝·平生自负风流 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-tang2-168 | 佳人 | 杜甫 | 唐 | 卒 770 | public-domain | S9 | 五言古诗 | 课外 · 唐诗 |
| ext-songci2-049 | 佳人醉·暮景萧萧雨霁 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci2-022 | 倾杯乐·皓月初圆暮云 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci2-020 | 倾杯乐·禁漏花深绣工 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci-003 | 八声甘州·对潇潇暮雨洒江天 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-tang2-047 | 八月十五夜赠张功曹 | 韩愈 | 唐 | 卒 824 | public-domain | S9 | 七言古诗 | 课外 · 唐诗 |
| ext-tang-014 | 八阵图 | 杜甫 | 唐 | 卒 770 | public-domain | S9 | 五绝 | 课外 · 唐诗 |
| ext-tang2-003 | 关山月 | 李白 | 唐 | 卒 762 | public-domain | S9 | 乐府 | 课外 · 唐诗 |
| ext-tang2-163 | 兵车行 | 杜甫 | 唐 | 卒 770 | public-domain | S9 | 乐府 | 课外 · 唐诗 |
| ext-tang2-232 | 凉州词二首 一 | 王之涣 | 唐 | 卒 742 | public-domain | S9 | 乐府 | 课外 · 唐诗 |
| ext-tang2-019 | 凉思 | 李商隐 | 唐 | 卒 858 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-songci2-064 | 凤栖梧・蝶恋花·帘下清歌帘外 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci2-027 | 凤衔杯·有美瑶卿能染 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci2-028 | 凤衔杯·追悔当初孤深 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-shijing-008 | 出其东门 | 佚名 | 先秦 | 年代上限 公元前 476 | public-domain | S9 | 四言 | 课外 · 诗经楚辞 |
| ext-tang2-184 | 列女操 | 孟郊 | 唐 | 卒 814 | public-domain | S9 | 乐府 | 课外 · 唐诗 |
| ext-tang2-225 | 初发扬子寄元大校书 | 韦应物 | 唐 | 卒 792 | public-domain | S9 | 五言古诗 | 课外 · 唐诗 |
| ext-tang2-130 | 利州南渡 | 温庭筠 | 唐 | 卒 866 | public-domain | S9 | 七言律诗 | 课外 · 唐诗 |
| ext-tang2-150 | 别房太尉墓 | 杜甫 | 唐 | 卒 770 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-songci2-003 | 剔银灯·昨夜因看蜀志 | 范仲淹 | 宋 | 卒 1052 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-tang2-020 | 北青萝 | 李商隐 | 唐 | 卒 858 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-tang2-242 | 南园十三首·其五 | 李贺 | 唐 | 卒 816 | public-domain | S9 | 七绝 | 课外 · 唐诗 |
| ext-songci-047 | 卜算子·不是爱风尘 | 严蕊 | 宋 | 年代上限 1279 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci-046 | 卜算子·我住长江头 | 李之仪 | 宋 | 卒 1117 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-hanwei-003 | 却东西门行 | 曹操 | 汉魏六朝 | 卒 220 | public-domain | S9 | 五古 | 课外 · 汉魏六朝 |
| ext-songci-039 | 双双燕·咏燕 | 史达祖 | 宋 | 年代上限 1279 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci2-030 | 受恩深·雅致装庭宇 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-tang2-113 | 古从军行 | 李颀 | 唐 | 卒 751 | public-domain | S9 | 乐府 | 课外 · 唐诗 |
| ext-tang2-117 | 古意 | 李颀 | 唐 | 卒 751 | public-domain | S9 | 七言古诗 | 课外 · 唐诗 |
| ext-tang2-034 | 古意呈补阙乔知之 | 沈佺期 | 唐 | 卒 713 | public-domain | S9 | 乐府 | 课外 · 唐诗 |
| ext-tang2-174 | 古柏行 | 杜甫 | 唐 | 卒 770 | public-domain | S9 | 七言古诗 | 课外 · 唐诗 |
| ext-tang2-023 | 台城 | 韦庄 | 唐 | 卒 910 | public-domain | S9 | 唐诗 | 课外 · 唐诗 |
| ext-tang2-121 | 同从弟销南斋玩月忆山阴崔少府 | 王昌龄 | 唐 | 卒 757 | public-domain | S9 | 五言古诗 | 课外 · 唐诗 |
| ext-tang2-192 | 同题仙游观 | 韩翃 | 唐 | 卒 788 | public-domain | S9 | 七言律诗 | 课外 · 唐诗 |
| ext-tang-063 | 后宫词 | 白居易 | 唐 | 卒 846 | public-domain | S9 | 七绝 | 课外 · 唐诗 |
| ext-shijing-005 | 君子于役 | 佚名 | 先秦 | 年代上限 公元前 476 | public-domain | S9 | 四言 | 课外 · 诗经楚辞 |
| ext-tang2-116 | 听安万善吹觱篥歌 | 李颀 | 唐 | 卒 751 | public-domain | S9 | 七言古诗 | 课外 · 唐诗 |
| ext-tang2-068 | 听弹琴 | 刘长卿 | 唐 | 卒 790 | public-domain | S9 | 五言绝句 | 课外 · 唐诗 |
| ext-tang2-064 | 听筝 | 李端 | 唐 | 年代上限 800 | public-domain | S9 | 五言绝句 | 课外 · 唐诗 |
| ext-tang2-118 | 听董大弹胡笳声兼寄语弄房给事 | 李颀 | 唐 | 卒 751 | public-domain | S9 | 七言古诗 | 课外 · 唐诗 |
| ext-tang-009 | 听蜀僧濬弹琴 | 李白 | 唐 | 卒 762 | public-domain | S9 | 五律 | 课外 · 唐诗 |
| ext-tang2-183 | 和乐天春词 | 刘禹锡 | 唐 | 卒 842 | public-domain | S9 | 七言绝句 | 课外 · 唐诗 |
| ext-tang2-090 | 和张仆射塞下曲 一 | 卢纶 | 唐 | 卒 780 | public-domain | S9 | 乐府 | 课外 · 唐诗 |
| ext-tang2-092 | 和张仆射塞下曲 三 | 卢纶 | 唐 | 卒 780 | public-domain | S9 | 乐府 | 课外 · 唐诗 |
| ext-tang2-091 | 和张仆射塞下曲 二 | 卢纶 | 唐 | 卒 780 | public-domain | S9 | 乐府 | 课外 · 唐诗 |
| ext-tang2-093 | 和张仆射塞下曲 四 | 卢纶 | 唐 | 卒 780 | public-domain | S9 | 乐府 | 课外 · 唐诗 |
| ext-tang2-161 | 和晋陵陆丞早春游望 | 杜审言 | 唐 | 卒 708 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-tang2-102 | 和贾舍人早朝大明宫之作 | 王维 | 唐 | 卒 761 | public-domain | S9 | 七言律诗 | 课外 · 唐诗 |
| ext-hanwei-009 | 咏怀八十二首·其一 | 阮籍 | 汉魏六朝 | 卒 263 | public-domain | S9 | 五古 | 课外 · 汉魏六朝 |
| ext-tang2-153 | 咏怀古迹五首 一 | 杜甫 | 唐 | 卒 770 | public-domain | S9 | 七言律诗 | 课外 · 唐诗 |
| ext-tang2-155 | 咏怀古迹五首 三 | 杜甫 | 唐 | 卒 770 | public-domain | S9 | 七言律诗 | 课外 · 唐诗 |
| ext-tang2-154 | 咏怀古迹五首 二 | 杜甫 | 唐 | 卒 770 | public-domain | S9 | 七言律诗 | 课外 · 唐诗 |
| ext-tang2-157 | 咏怀古迹五首 五 | 杜甫 | 唐 | 卒 770 | public-domain | S9 | 七言律诗 | 课外 · 唐诗 |
| ext-tang2-156 | 咏怀古迹五首 四 | 杜甫 | 唐 | 卒 770 | public-domain | S9 | 七言律诗 | 课外 · 唐诗 |
| ext-tang2-166 | 哀江头 | 杜甫 | 唐 | 卒 770 | public-domain | S9 | 乐府 | 课外 · 唐诗 |
| ext-tang2-167 | 哀王孙 | 杜甫 | 唐 | 卒 770 | public-domain | S9 | 乐府 | 课外 · 唐诗 |
| ext-tang-046 | 哥舒歌 | 西鄙人 | 唐 | 年代上限 907 | public-domain | S9 | 五绝 | 课外 · 唐诗 |
| ext-songci-045 | 唐多令·惜别 | 吴文英 | 宋 | 卒 1260 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci-038 | 唐多令·芦叶满汀洲 | 刘过 | 宋 | 卒 1206 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-tang2-067 | 喜外弟卢纶见宿 | 司空曙 | 唐 | 年代上限 907 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-tang2-062 | 喜见外弟又言别 | 李益 | 唐 | 卒 829 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-yuanqu-001 | 四块玉·别情 | 关汉卿 | 元 | 年代上限 1368 | public-domain | S9 | 曲 | 课外 · 元曲 |
| ext-tang2-001 | 在岳咏蝉 | 骆宾王 | 唐 | 卒 684 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-tang-018 | 在狱咏蝉 | 骆宾王 | 唐 | 卒 684 | public-domain | S9 | 五律 | 课外 · 唐诗 |
| ext-tang-036 | 塞上听吹笛 | 高适 | 唐 | 卒 765 | public-domain | S9 | 七绝 | 课外 · 唐诗 |
| ext-tang-032 | 塞下曲·饮马渡秋水 | 王昌龄 | 唐 | 卒 757 | public-domain | S9 | 五古 | 课外 · 唐诗 |
| ext-tang2-120 | 塞下曲四首 一 | 王昌龄 | 唐 | 卒 757 | public-domain | S9 | 乐府 | 课外 · 唐诗 |
| ext-yuanqu-015 | 塞鸿秋·浔阳即景 | 周德清 | 元 | 年代上限 1368 | public-domain | S9 | 曲 | 课外 · 元曲 |
| ext-tang2-080 | 夏日南亭怀辛大 | 孟浩然 | 唐 | 卒 740 | public-domain | S9 | 五言古诗 | 课外 · 唐诗 |
| ext-tang2-198 | 夕次盱眙县 | 韦应物 | 唐 | 卒 792 | public-domain | S9 | 五言古诗 | 课外 · 唐诗 |
| ext-tang2-082 | 夜归鹿门山歌 | 孟浩然 | 唐 | 卒 740 | public-domain | S9 | 七言古诗 | 课外 · 唐诗 |
| ext-tang-008 | 夜泊牛渚怀古 | 李白 | 唐 | 卒 762 | public-domain | S9 | 五律 | 课外 · 唐诗 |
| ext-tang-062 | 夜雪 | 白居易 | 唐 | 卒 846 | public-domain | S9 | 五绝 | 课外 · 唐诗 |
| ext-yuanqu-002 | 大德歌·春 | 关汉卿 | 元 | 年代上限 1368 | public-domain | S9 | 曲 | 课外 · 元曲 |
| ext-yuanqu-004 | 天净沙·冬 | 白朴 | 元 | 年代上限 1368 | public-domain | S9 | 曲 | 课外 · 元曲 |
| ext-yuanqu-003 | 天净沙·春 | 白朴 | 元 | 年代上限 1368 | public-domain | S9 | 曲 | 课外 · 元曲 |
| ext-yuanqu-006 | 天净沙·秋 | 马致远 | 元 | 卒 1321 | public-domain | S9 | 曲 | 课外 · 元曲 |
| ext-tang2-148 | 天末忆李白 | 杜甫 | 唐 | 卒 770 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-songci-029 | 太常引·建康中秋夜为吕叔潜赋 | 辛弃疾 | 宋 | 卒 1207 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-tang2-204 | 奉和中书舍人贾至早朝大明宫 | 岑参 | 唐 | 卒 770 | public-domain | S9 | 七言律诗 | 课外 · 唐诗 |
| ext-tang2-101 | 奉和圣制从蓬莱向兴庆阁道中留春雨中春望之作应制 | 王维 | 唐 | 卒 761 | public-domain | S9 | 七言律诗 | 课外 · 唐诗 |
| ext-tang2-149 | 奉济驿重送严公四韵 | 杜甫 | 唐 | 卒 770 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-songci2-036 | 女冠子·断云残雨 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci2-061 | 婆罗门令·昨宵里恁和衣 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-tang2-214 | 子夜吴歌 冬歌 | 李白 | 唐 | 卒 762 | public-domain | S9 | 乐府 | 课外 · 唐诗 |
| ext-tang2-213 | 子夜吴歌 夏歌 | 李白 | 唐 | 卒 762 | public-domain | S9 | 乐府 | 课外 · 唐诗 |
| ext-tang2-212 | 子夜吴歌 春歌 | 李白 | 唐 | 卒 762 | public-domain | S9 | 乐府 | 课外 · 唐诗 |
| ext-tang-006 | 子夜吴歌·秋歌 | 李白 | 唐 | 卒 762 | public-domain | S9 | 五古 | 课外 · 唐诗 |
| ext-tang2-228 | 子夜四时歌四首 夏歌 | 李白 | 唐 | 卒 762 | public-domain | S9 | 乐府 | 课外 · 唐诗 |
| ext-tang2-134 | 孤鴈 二 | 崔涂 | 唐 | 年代上限 907 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-songci2-045 | 定风波·伫立长堤淡荡 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci2-004 | 定风波·罗绮满城春欲 | 范仲淹 | 宋 | 卒 1052 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci-013 | 定风波·莫听穿林打叶声 | 苏轼 | 宋 | 卒 1101 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-tang2-089 | 客夜与故人偶集 | 戴叔伦 | 唐 | 卒 789 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-tang2-218 | 宣州谢朓楼饯别校书叔云 | 李白 | 唐 | 卒 762 | public-domain | S9 | 七言古诗 | 课外 · 唐诗 |
| ext-tang2-024 | 宫词 | 薛逢 | 唐 | 年代上限 907 | public-domain | S9 | 七言律诗 | 课外 · 唐诗 |
| ext-tang2-136 | 宫词二首 一 | 张祜 | 唐 | 卒 852 | public-domain | S9 | 五言绝句 | 课外 · 唐诗 |
| ext-tang-041 | 宫词二首·其一 | 张祜 | 唐 | 卒 852 | public-domain | S9 | 五绝 | 课外 · 唐诗 |
| ext-tang2-236 | 宫词五首 二 | 顾况 | 唐 | 年代上限 907 | public-domain | S9 | 唐诗 | 课外 · 唐诗 |
| ext-tang2-081 | 宿业师山房期丁大不至 | 孟浩然 | 唐 | 卒 740 | public-domain | S9 | 五言古诗 | 课外 · 唐诗 |
| ext-tang2-151 | 宿府 | 杜甫 | 唐 | 卒 770 | public-domain | S9 | 七言律诗 | 课外 · 唐诗 |
| ext-tang-022 | 宿桐庐江寄广陵旧游 | 孟浩然 | 唐 | 卒 740 | public-domain | S9 | 五律 | 课外 · 唐诗 |
| ext-tang2-124 | 宿王昌龄隐居 | 常建 | 唐 | 年代上限 780 | public-domain | S9 | 五言古诗 | 课外 · 唐诗 |
| ext-tang-068 | 宿骆氏亭寄怀崔雍崔衮 | 李商隐 | 唐 | 卒 858 | public-domain | S9 | 七绝 | 课外 · 唐诗 |
| ext-tang2-060 | 寄人 一 | 张泌 | 唐 | 年代上限 975 | public-domain | S9 | 七言绝句 | 课外 · 唐诗 |
| ext-tang2-007 | 寄令狐郎中 | 李商隐 | 唐 | 卒 858 | public-domain | S9 | 七言绝句 | 课外 · 唐诗 |
| ext-tang2-194 | 寄全椒山中道士 | 韦应物 | 唐 | 卒 792 | public-domain | S9 | 五言古诗 | 课外 · 唐诗 |
| ext-tang2-203 | 寄左省杜拾遗 | 岑参 | 唐 | 卒 770 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-tang2-193 | 寄李儋元锡 | 韦应物 | 唐 | 卒 792 | public-domain | S9 | 七言律诗 | 课外 · 唐诗 |
| ext-hanwei-022 | 寄王琳 | 庾信 | 汉魏六朝 | 卒 581 | public-domain | S9 | 五绝 | 课外 · 汉魏六朝 |
| ext-tang2-173 | 寄韩谏议 | 杜甫 | 唐 | 卒 770 | public-domain | S9 | 七言古诗 | 课外 · 唐诗 |
| ext-tang2-073 | 寻南溪常山道人隐居 | 刘长卿 | 唐 | 卒 790 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-tang2-107 | 寻西山隐者不遇 | 丘为 | 唐 | 年代上限 907 | public-domain | S9 | 五言古诗 | 课外 · 唐诗 |
| ext-tang2-182 | 寻陆鸿渐不遇 | 皎然 | 唐 | 年代上限 907 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-yuanqu-008 | 寿阳曲·潇湘夜雨 | 马致远 | 元 | 卒 1321 | public-domain | S9 | 曲 | 课外 · 元曲 |
| ext-yuanqu-007 | 寿阳曲·远浦帆归 | 马致远 | 元 | 卒 1321 | public-domain | S9 | 曲 | 课外 · 元曲 |
| ext-tang2-052 | 将赴吴兴登乐游原一绝 | 杜牧 | 唐 | 卒 852 | public-domain | S9 | 七言绝句 | 课外 · 唐诗 |
| ext-songci2-046 | 尉迟杯·宠佳丽 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-tang-049 | 小松 | 杜荀鹤 | 唐 | 卒 904 | public-domain | S9 | 七绝 | 课外 · 唐诗 |
| ext-songci-027 | 小重山·昨夜寒蛩不住鸣 | 岳飞 | 宋 | 卒 1142 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci-020 | 少年游·并刀如水 | 周邦彦 | 宋 | 卒 1121 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-tang-004 | 少年行四首·其一 | 王维 | 唐 | 卒 761 | public-domain | S9 | 七绝 | 课外 · 唐诗 |
| ext-songci2-008 | 尾犯·夜雨滴空阶孤 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-tang-024 | 山中 | 王勃 | 唐 | 卒 676 | public-domain | S9 | 五绝 | 课外 · 唐诗 |
| ext-tang-050 | 山中寡妇 | 杜荀鹤 | 唐 | 卒 904 | public-domain | S9 | 七律 | 课外 · 唐诗 |
| ext-hanwei-024 | 山中杂诗 | 吴均 | 汉魏六朝 | 卒 520 | public-domain | S9 | 五绝 | 课外 · 汉魏六朝 |
| ext-tang2-237 | 山中留客 | 张旭 | 唐 | 卒 759 | public-domain | S9 | 七绝 | 课外 · 唐诗 |
| ext-tang2-239 | 山中问答 | 李白 | 唐 | 卒 762 | public-domain | S9 | 七绝 | 课外 · 唐诗 |
| ext-yuanqu-010 | 山坡羊·北邙山怀古 | 张养浩 | 元 | 卒 1329 | public-domain | S9 | 曲 | 课外 · 元曲 |
| ext-yuanqu-009 | 山坡羊·未央怀古 | 张养浩 | 元 | 卒 1329 | public-domain | S9 | 曲 | 课外 · 元曲 |
| ext-tang-034 | 山房春事二首·其二 | 岑参 | 唐 | 卒 770 | public-domain | S9 | 七绝 | 课外 · 唐诗 |
| ext-tang2-046 | 山石 | 韩愈 | 唐 | 卒 824 | public-domain | S9 | 七言古诗 | 课外 · 唐诗 |
| ext-tang2-087 | 岁暮归南山 | 孟浩然 | 唐 | 卒 740 | public-domain | S9 | 唐诗 | 课外 · 唐诗 |
| ext-tang2-088 | 岁除夜有怀 | 孟浩然 | 唐 | 卒 740 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-tang2-106 | 崔九欲往南山马上口号与别 | 裴迪 | 唐 | 年代上限 907 | public-domain | S9 | 五言绝句 | 课外 · 唐诗 |
| ext-songci2-056 | 巫山一段云·六六真游洞三 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci2-058 | 巫山一段云·清旦朝金母斜 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci2-057 | 巫山一段云·琪树罗三殿金 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci2-060 | 巫山一段云·萧氏贤夫妇茅 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci2-059 | 巫山一段云·阆苑年华永嬉 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-tang2-049 | 已凉 | 韩偓 | 唐 | 卒 923 | public-domain | S9 | 七言绝句 | 课外 · 唐诗 |
| ext-tang2-135 | 巴山道中除夜书怀 | 崔涂 | 唐 | 年代上限 907 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-tang2-017 | 常娥 | 李商隐 | 唐 | 卒 858 | public-domain | S9 | 七言绝句 | 课外 · 唐诗 |
| ext-tang2-216 | 庐山谣寄卢侍御虚舟 | 李白 | 唐 | 卒 762 | public-domain | S9 | 七言古诗 | 课外 · 唐诗 |
| ext-hanwei-014 | 归园田居·其三 | 陶渊明 | 汉魏六朝 | 卒 427 | public-domain | S9 | 五古 | 课外 · 汉魏六朝 |
| ext-tang2-098 | 归嵩山作 | 王维 | 唐 | 卒 761 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-songci2-053 | 归朝欢·别岸扁舟三两 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-tang2-234 | 征怨 | 柳中庸 | 唐 | 年代上限 907 | public-domain | S9 | 七言绝句 | 课外 · 唐诗 |
| ext-songci2-048 | 征部乐·雅欢幽会良辰 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci2-052 | 御街行·前时小饮春庭 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci2-051 | 御街行·燔柴烟断星河 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci2-002 | 御街行·纷纷堕叶飘香 | 范仲淹 | 宋 | 卒 1052 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-tang2-222 | 怨情 | 李白 | 唐 | 卒 762 | public-domain | S9 | 五言绝句 | 课外 · 唐诗 |
| ext-songci-050 | 惜分飞·泪湿阑干花著露 | 毛滂 | 宋 | 卒 1124 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci2-043 | 惜春郎·玉肌琼艳新妆 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-tang2-181 | 感遇十二首 七 | 张九龄 | 唐 | 卒 740 | public-domain | S9 | 五言古诗 | 课外 · 唐诗 |
| ext-tang2-179 | 感遇十二首 二 | 张九龄 | 唐 | 卒 740 | public-domain | S9 | 五言古诗 | 课外 · 唐诗 |
| ext-tang2-180 | 感遇十二首 四 | 张九龄 | 唐 | 卒 740 | public-domain | S9 | 五言古诗 | 课外 · 唐诗 |
| ext-tang-020 | 感遇十二首·其一 | 张九龄 | 唐 | 卒 740 | public-domain | S9 | 五古 | 课外 · 唐诗 |
| ext-songci2-047 | 慢卷绸·闲窗烛暗孤帏 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-hanwei-025 | 折杨柳歌辞·其五 | 佚名 | 汉魏六朝 | 年代上限 581 | public-domain | S9 | 五绝 | 课外 · 汉魏六朝 |
| ext-yuanqu-012 | 折桂令·九日 | 张可久 | 元 | 年代上限 1368 | public-domain | S9 | 曲 | 课外 · 元曲 |
| ext-yuanqu-013 | 折桂令·春情 | 徐再思 | 元 | 年代上限 1368 | public-domain | S9 | 曲 | 课外 · 元曲 |
| ext-yuanqu-017 | 折桂令·荆溪即事 | 乔吉 | 元 | 年代上限 1368 | public-domain | S9 | 曲 | 课外 · 元曲 |
| ext-hanwei-021 | 拟咏怀·其十一 | 庾信 | 汉魏六朝 | 卒 581 | public-domain | S9 | 五古 | 课外 · 汉魏六朝 |
| ext-hanwei-019 | 拟行路难·其六 | 鲍照 | 汉魏六朝 | 卒 466 | public-domain | S9 | 杂言 | 课外 · 汉魏六朝 |
| ext-songci-028 | 摸鱼儿·更能消几番风雨 | 辛弃疾 | 宋 | 卒 1207 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci2-012 | 斗百花·满搦宫腰纤细 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci2-011 | 斗百花·煦色韶光明媚 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci2-010 | 斗百花·飒飒霜飘鸳瓦 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-tang2-004 | 新嫁娘词三首 三 | 王建 | 唐 | 卒 830 | public-domain | S9 | 五言绝句 | 课外 · 唐诗 |
| ext-tang2-071 | 新年作 | 刘长卿 | 唐 | 卒 790 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-tang-013 | 旅夜书怀 | 杜甫 | 唐 | 卒 770 | public-domain | S9 | 五律 | 课外 · 唐诗 |
| ext-tang2-057 | 旅宿 | 杜牧 | 唐 | 卒 852 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-tang2-010 | 无题二首 一 | 李商隐 | 唐 | 卒 858 | public-domain | S9 | 七言律诗 | 课外 · 唐诗 |
| ext-tang2-018 | 无题二首 二 | 李商隐 | 唐 | 卒 858 | public-domain | S9 | 七言律诗 | 课外 · 唐诗 |
| ext-tang2-011 | 无题四首 一 | 李商隐 | 唐 | 卒 858 | public-domain | S9 | 七言律诗 | 课外 · 唐诗 |
| ext-tang2-012 | 无题四首 二 | 李商隐 | 唐 | 卒 858 | public-domain | S9 | 七言律诗 | 课外 · 唐诗 |
| ext-tang-023 | 早寒江上有怀 | 孟浩然 | 唐 | 卒 740 | public-domain | S9 | 五律 | 课外 · 唐诗 |
| ext-tang-038 | 早梅 | 张谓 | 唐 | 卒 777 | public-domain | S9 | 七绝 | 课外 · 唐诗 |
| ext-songci2-009 | 早梅芳・喜迁莺·海霞红山烟翠 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-tang2-058 | 早秋三首 一 | 许浑 | 唐 | 卒 858 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-tang2-050 | 春宫怨 | 杜荀鹤 | 唐 | 卒 904 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-tang2-122 | 春宫曲 | 王昌龄 | 唐 | 卒 757 | public-domain | S9 | 七言绝句 | 课外 · 唐诗 |
| ext-tang2-146 | 春宿左省 | 杜甫 | 唐 | 卒 770 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-tang2-211 | 春思 | 李白 | 唐 | 卒 762 | public-domain | S9 | 五言古诗 | 课外 · 唐诗 |
| ext-tang-045 | 春怨·打起黄莺儿 | 金昌绪 | 唐 | 年代上限 907 | public-domain | S9 | 五绝 | 课外 · 唐诗 |
| ext-tang-040 | 春怨·纱窗日落渐黄昏 | 刘方平 | 唐 | 年代上限 907 | public-domain | S9 | 七绝 | 课外 · 唐诗 |
| ext-tang2-119 | 春泛若耶溪 | 綦毋潜 | 唐 | 年代上限 907 | public-domain | S9 | 五言古诗 | 课外 · 唐诗 |
| ext-tang2-016 | 春雨 | 李商隐 | 唐 | 卒 858 | public-domain | S9 | 七言律诗 | 课外 · 唐诗 |
| ext-tang-055 | 春雪 | 韩愈 | 唐 | 卒 824 | public-domain | S9 | 七绝 | 课外 · 唐诗 |
| ext-songci2-016 | 昼夜乐·洞房记得初相 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci2-017 | 昼夜乐·秀香家住桃花 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-tang2-094 | 晚次鄂州 | 卢纶 | 唐 | 卒 780 | public-domain | S9 | 七言律诗 | 课外 · 唐诗 |
| ext-hanwei-017 | 晚登三山还望京邑 | 谢朓 | 汉魏六朝 | 卒 499 | public-domain | S9 | 五古 | 课外 · 汉魏六朝 |
| ext-tang2-141 | 晨诣超师院读禅经 | 柳宗元 | 唐 | 卒 819 | public-domain | S9 | 五言古诗 | 课外 · 唐诗 |
| ext-songci-042 | 暗香·旧时月色 | 姜夔 | 宋 | 卒 1221 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-tang-052 | 暮春归故山草堂 | 钱起 | 唐 | 卒 782 | public-domain | S9 | 七绝 | 课外 · 唐诗 |
| ext-tang-026 | 曲池荷 | 卢照邻 | 唐 | 卒 686 | public-domain | S9 | 五绝 | 课外 · 唐诗 |
| ext-songci2-024 | 曲玉管·陇首云飞江边 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-tang2-221 | 月下独酌四首 一 | 李白 | 唐 | 卒 762 | public-domain | S9 | 五言古诗 | 课外 · 唐诗 |
| ext-tang-007 | 月下独酌四首·其一 | 李白 | 唐 | 卒 762 | public-domain | S9 | 五古 | 课外 · 唐诗 |
| ext-shijing-012 | 月出 | 佚名 | 先秦 | 年代上限 公元前 476 | public-domain | S9 | 四言 | 课外 · 诗经楚辞 |
| ext-tang-012 | 月夜 | 杜甫 | 唐 | 卒 770 | public-domain | S9 | 五律 | 课外 · 唐诗 |
| ext-tang-039 | 月夜·更深月色半人家 | 刘方平 | 唐 | 年代上限 907 | public-domain | S9 | 七绝 | 课外 · 唐诗 |
| ext-tang-019 | 望月怀远 | 张九龄 | 唐 | 卒 740 | public-domain | S9 | 五律 | 课外 · 唐诗 |
| ext-songci-015 | 望江南·超然台作 | 苏轼 | 宋 | 卒 1101 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-tang2-111 | 望蓟门 | 祖咏 | 唐 | 年代上限 907 | public-domain | S9 | 七言律诗 | 课外 · 唐诗 |
| ext-shijing-004 | 木瓜 | 佚名 | 先秦 | 年代上限 公元前 476 | public-domain | S9 | 四言 | 课外 · 诗经楚辞 |
| ext-tang2-032 | 杂诗 十三 | 无名氏 | 唐 | 年代上限 907 | public-domain | S9 | 七言绝句 | 课外 · 唐诗 |
| ext-tang2-033 | 杂诗三首 三 | 沈佺期 | 唐 | 卒 713 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-tang2-104 | 杂诗三首 二 | 王维 | 唐 | 卒 761 | public-domain | S9 | 五言绝句 | 课外 · 唐诗 |
| ext-tang-001 | 杂诗三首·其二 | 王维 | 唐 | 卒 761 | public-domain | S9 | 五绝 | 课外 · 唐诗 |
| ext-hanwei-011 | 杂诗十二首·其一 | 陶渊明 | 汉魏六朝 | 卒 427 | public-domain | S9 | 五古 | 课外 · 汉魏六朝 |
| ext-tang2-160 | 杜少府之任蜀州 | 王勃 | 唐 | 卒 676 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-shijing-013 | 柏舟 | 佚名 | 先秦 | 年代上限 公元前 476 | public-domain | S9 | 四言 | 课外 · 诗经楚辞 |
| ext-songci2-033 | 柳初新·东郊向晓星杓 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci2-018 | 柳腰轻·英英妙舞腰肢 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-shijing-001 | 桃夭 | 佚名 | 先秦 | 年代上限 公元前 476 | public-domain | S9 | 四言 | 课外 · 诗经楚辞 |
| ext-tang2-040 | 桃源行 | 王维 | 唐 | 卒 761 | public-domain | S9 | 乐府 | 课外 · 唐诗 |
| ext-tang-037 | 桃花溪 | 张旭 | 唐 | 卒 759 | public-domain | S9 | 七绝 | 课外 · 唐诗 |
| ext-hanwei-020 | 梅花落 | 鲍照 | 汉魏六朝 | 卒 466 | public-domain | S9 | 杂言 | 课外 · 汉魏六朝 |
| ext-tang2-169 | 梦李白二首 一 | 杜甫 | 唐 | 卒 770 | public-domain | S9 | 唐诗 | 课外 · 唐诗 |
| ext-tang2-170 | 梦李白二首 二 | 杜甫 | 唐 | 卒 770 | public-domain | S9 | 五言古诗 | 课外 · 唐诗 |
| ext-songci2-026 | 梦还京·夜来匆匆饮散 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-tang2-025 | 楚江怀古三首 一 | 马戴 | 唐 | 年代上限 907 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-tang-027 | 正月十五夜 | 苏味道 | 唐 | 卒 705 | public-domain | S9 | 五律 | 课外 · 唐诗 |
| ext-hanwei-002 | 步出夏门行·冬十月 | 曹操 | 汉魏六朝 | 卒 220 | public-domain | S9 | 四言 | 课外 · 汉魏六朝 |
| ext-songci-024 | 武陵春·风住尘香花已尽 | 李清照 | 宋 | 卒 1155 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-shijing-002 | 汉广 | 佚名 | 先秦 | 年代上限 公元前 476 | public-domain | S9 | 四言 | 课外 · 诗经楚辞 |
| ext-tang2-100 | 汉江临泛 | 王维 | 唐 | 卒 761 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-tang2-226 | 江南曲 | 李益 | 唐 | 卒 829 | public-domain | S9 | 乐府 | 课外 · 唐诗 |
| ext-tang2-063 | 江南词 | 李益 | 唐 | 卒 829 | public-domain | S9 | 乐府 | 课外 · 唐诗 |
| ext-tang2-075 | 江州重别薛六柳八二员外 | 刘长卿 | 唐 | 卒 790 | public-domain | S9 | 七言律诗 | 课外 · 唐诗 |
| ext-yuanqu-005 | 沉醉东风·渔夫 | 白朴 | 元 | 年代上限 1368 | public-domain | S9 | 曲 | 课外 · 元曲 |
| ext-yuanqu-016 | 沉醉东风·秋景 | 卢挚 | 元 | 年代上限 1368 | public-domain | S9 | 曲 | 课外 · 元曲 |
| ext-tang2-028 | 没蕃故人 | 张籍 | 唐 | 卒 830 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-songci2-062 | 法曲献仙音·追想秦楼心事 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-tang2-041 | 洛阳女儿行 | 王维 | 唐 | 卒 761 | public-domain | S9 | 乐府 | 课外 · 唐诗 |
| ext-songci-017 | 浣溪沙·漠漠轻寒上小楼 | 秦观 | 宋 | 卒 1100 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-tang2-223 | 淮上喜会梁川故人 | 韦应物 | 唐 | 卒 792 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-songci-049 | 清平乐·春归何处 | 黄庭坚 | 宋 | 卒 1105 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-tang2-125 | 清平调 一 | 李白 | 唐 | 卒 762 | public-domain | S9 | 乐府 | 课外 · 唐诗 |
| ext-tang2-127 | 清平调 三 | 李白 | 唐 | 卒 762 | public-domain | S9 | 乐府 | 课外 · 唐诗 |
| ext-tang2-126 | 清平调 二 | 李白 | 唐 | 卒 762 | public-domain | S9 | 乐府 | 课外 · 唐诗 |
| ext-tang2-210 | 清平调词三首 二 | 李白 | 唐 | 卒 762 | public-domain | S9 | 乐府 | 课外 · 唐诗 |
| ext-tang2-085 | 清明日宴梅道士房 | 孟浩然 | 唐 | 卒 740 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-yuanqu-014 | 清江引·惜别 | 贯云石 | 元 | 年代上限 1368 | public-domain | S9 | 曲 | 课外 · 元曲 |
| ext-tang2-144 | 渔翁 | 柳宗元 | 唐 | 卒 819 | public-domain | S9 | 七言古诗 | 课外 · 唐诗 |
| ext-tang-021 | 渡汉江 | 宋之问 | 唐 | 卒 712 | public-domain | S9 | 五绝 | 课外 · 唐诗 |
| ext-tang2-105 | 渭城曲 | 王维 | 唐 | 卒 761 | public-domain | S9 | 乐府 | 课外 · 唐诗 |
| ext-tang2-037 | 渭川田家 | 王维 | 唐 | 卒 761 | public-domain | S9 | 五言古诗 | 课外 · 唐诗 |
| ext-hanwei-018 | 游东田 | 谢朓 | 汉魏六朝 | 卒 499 | public-domain | S9 | 五古 | 课外 · 汉魏六朝 |
| ext-tang2-143 | 溪居 | 柳宗元 | 唐 | 卒 819 | public-domain | S9 | 五言古诗 | 课外 · 唐诗 |
| ext-tang-025 | 滕王阁诗 | 王勃 | 唐 | 卒 676 | public-domain | S9 | 七古 | 课外 · 唐诗 |
| ext-songci2-025 | 满朝欢·花隔铜壶露晞 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci-026 | 满江红·怒发冲冠 | 岳飞 | 宋 | 卒 1142 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-tang2-026 | 灞上秋居 | 马戴 | 唐 | 年代上限 907 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-songci-025 | 点绛唇·蹴罢秋千 | 李清照 | 宋 | 卒 1155 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-hanwei-004 | 燕歌行·秋风萧瑟 | 曹丕 | 汉魏六朝 | 卒 226 | public-domain | S9 | 七古 | 课外 · 汉魏六朝 |
| ext-tang-029 | 独不见 | 沈佺期 | 唐 | 卒 713 | public-domain | S9 | 七律 | 课外 · 唐诗 |
| ext-tang2-045 | 玉台体十二首 十一 | 权德舆 | 唐 | 卒 818 | public-domain | S9 | 五言绝句 | 课外 · 唐诗 |
| ext-songci2-006 | 玉女摇仙佩·飞琼伴侣偶别 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci2-038 | 玉楼春·凤楼郁郁呈嘉 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci-009 | 玉楼春·尊前拟把归期说 | 欧阳修 | 宋 | 卒 1072 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci2-040 | 玉楼春·星闱上笏金章 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci2-037 | 玉楼春·昭华夜醮连清 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci-021 | 玉楼春·桃溪不作从容住 | 周邦彦 | 宋 | 卒 1121 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci2-039 | 玉楼春·皇都今夕知何 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci2-041 | 玉楼春·阆风歧路连银 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-tang2-209 | 玉阶怨 | 李白 | 唐 | 卒 762 | public-domain | S9 | 乐府 | 课外 · 唐诗 |
| ext-tang2-114 | 琴歌 | 李颀 | 唐 | 卒 751 | public-domain | S9 | 七言古诗 | 课外 · 唐诗 |
| ext-tang2-015 | 瑶池 | 李商隐 | 唐 | 卒 858 | public-domain | S9 | 七言绝句 | 课外 · 唐诗 |
| ext-tang-069 | 瑶瑟怨 | 温庭筠 | 唐 | 卒 866 | public-domain | S9 | 七绝 | 课外 · 唐诗 |
| ext-songci2-014 | 甘草子·秋尽 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci2-013 | 甘草子·秋暮 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci-008 | 生查子·元夕 | 欧阳修 | 宋 | 卒 1072 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-tang-003 | 田园乐七首·其六 | 王维 | 唐 | 卒 761 | public-domain | S9 | 六言 | 课外 · 唐诗 |
| ext-tang2-084 | 留别王侍御维 | 孟浩然 | 唐 | 卒 740 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-songci-043 | 疏影·苔枝缀玉 | 姜夔 | 宋 | 卒 1221 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-tang2-142 | 登柳州城楼寄漳汀封连四州 | 柳宗元 | 唐 | 卒 819 | public-domain | S9 | 七言律诗 | 课外 · 唐诗 |
| ext-tang-016 | 登楼 | 杜甫 | 唐 | 卒 770 | public-domain | S9 | 七律 | 课外 · 唐诗 |
| ext-hanwei-015 | 登池上楼 | 谢灵运 | 汉魏六朝 | 卒 433 | public-domain | S9 | 五古 | 课外 · 汉魏六朝 |
| ext-tang2-241 | 登科后 | 孟郊 | 唐 | 卒 814 | public-domain | S9 | 七绝 | 课外 · 唐诗 |
| ext-tang2-220 | 登金陵凤凰台 | 李白 | 唐 | 卒 762 | public-domain | S9 | 七言律诗 | 课外 · 唐诗 |
| ext-hanwei-005 | 白马篇 | 曹植 | 汉魏六朝 | 卒 232 | public-domain | S9 | 五古 | 课外 · 汉魏六朝 |
| ext-tang2-176 | 盖罗缝 一 | 不详 | 唐 | 年代上限 907 | public-domain | S9 | 乐府 | 课外 · 唐诗 |
| ext-songci-035 | 相见欢·金陵城上西楼 | 朱敦儒 | 宋 | 卒 1159 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci2-031 | 看花回·屈指劳生百岁 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci2-032 | 看花回·玉墄金阶舞舜 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-hanwei-016 | 石壁精舍还湖中作 | 谢灵运 | 汉魏六朝 | 卒 433 | public-domain | S9 | 五古 | 课外 · 汉魏六朝 |
| ext-tang2-190 | 石鱼湖上醉歌 | 元结 | 唐 | 卒 772 | public-domain | S9 | 唐诗 | 课外 · 唐诗 |
| ext-songci-005 | 破阵子·燕子来时新社 | 晏殊 | 宋 | 卒 1055 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-shijing-003 | 硕鼠 | 佚名 | 先秦 | 年代上限 公元前 476 | public-domain | S9 | 四言 | 课外 · 诗经楚辞 |
| ext-tang-033 | 碛中作 | 岑参 | 唐 | 卒 770 | public-domain | S9 | 七绝 | 课外 · 唐诗 |
| ext-tang-047 | 社日 | 王驾 | 唐 | 年代上限 907 | public-domain | S9 | 七绝 | 课外 · 唐诗 |
| ext-tang-064 | 秋夕 | 杜牧 | 唐 | 卒 852 | public-domain | S9 | 七绝 | 课外 · 唐诗 |
| ext-tang-053 | 秋夜寄邱员外 | 韦应物 | 唐 | 卒 792 | public-domain | S9 | 五绝 | 课外 · 唐诗 |
| ext-tang2-140 | 秋夜曲 | 王涯 | 唐 | 卒 835 | public-domain | S9 | 乐府 | 课外 · 唐诗 |
| ext-songci2-055 | 秋夜月・相见欢·当初聚散 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-tang2-072 | 秋日登吴公台上寺远眺寺即陈将吴明彻战场 | 刘长卿 | 唐 | 卒 790 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-tang2-059 | 秋日赴阙题潼关驿楼 | 许浑 | 唐 | 卒 858 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-tang-010 | 秋浦歌十七首·其十五 | 李白 | 唐 | 卒 762 | public-domain | S9 | 五绝 | 课外 · 唐诗 |
| ext-tang2-079 | 秋登兰山寄张五 | 孟浩然 | 唐 | 卒 740 | public-domain | S9 | 五言古诗 | 课外 · 唐诗 |
| ext-tang2-083 | 秦中感秋寄远上人 | 孟浩然 | 唐 | 卒 740 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-tang-005 | 积雨辋川庄作 | 王维 | 唐 | 卒 761 | public-domain | S9 | 七律 | 课外 · 唐诗 |
| ext-hanwei-013 | 移居二首·其一 | 陶渊明 | 汉魏六朝 | 卒 427 | public-domain | S9 | 五古 | 课外 · 汉魏六朝 |
| ext-tang2-021 | 章台夜思 | 韦庄 | 唐 | 卒 910 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-tang-057 | 竹枝词二首·其一 | 刘禹锡 | 唐 | 卒 842 | public-domain | S9 | 七绝 | 课外 · 唐诗 |
| ext-songci2-021 | 笛家弄・笛家·花发西园草薰 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-tang2-009 | 筹笔驿 | 李商隐 | 唐 | 卒 858 | public-domain | S9 | 七言律诗 | 课外 · 唐诗 |
| ext-tang2-097 | 终南别业 | 王维 | 唐 | 卒 761 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-tang2-099 | 终南山 | 王维 | 唐 | 卒 761 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-tang2-112 | 终南望余雪 | 祖咏 | 唐 | 年代上限 907 | public-domain | S9 | 五言绝句 | 课外 · 唐诗 |
| ext-tang2-002 | 经邹鲁祭孔子而叹之 | 明皇帝 | 唐 | 卒 762 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-tang-011 | 绝句二首·其二 | 杜甫 | 唐 | 卒 770 | public-domain | S9 | 五绝 | 课外 · 唐诗 |
| ext-shijing-014 | 绸缪 | 佚名 | 先秦 | 年代上限 公元前 476 | public-domain | S9 | 四言 | 课外 · 诗经楚辞 |
| ext-tang2-039 | 老将行 | 王维 | 唐 | 卒 761 | public-domain | S9 | 乐府 | 课外 · 唐诗 |
| ext-tang2-076 | 自夏口至鹦鹉洲夕望岳阳寄源中丞 | 刘长卿 | 唐 | 卒 790 | public-domain | S9 | 七言律诗 | 课外 · 唐诗 |
| ext-tang2-129 | 自河南经乱关内阻饥兄弟离散各在一处因望月有感聊书所怀寄上浮梁大兄於潜七兄乌江十五兄兼示符离及下邽弟妹 | 白居易 | 唐 | 卒 846 | public-domain | S9 | 唐诗 | 课外 · 唐诗 |
| ext-tang2-147 | 至德二载甫自京金光门出问道归凤翔乾元初从左拾遗移华州掾与亲故别因出此门有悲往事 | 杜甫 | 唐 | 卒 770 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-tang2-123 | 芙蓉楼送辛渐二首 一 | 王昌龄 | 唐 | 卒 757 | public-domain | S9 | 七言绝句 | 课外 · 唐诗 |
| ext-songci2-001 | 苏幕遮·碧云天黄叶地 | 范仲淹 | 宋 | 卒 1052 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-tang2-132 | 苏武庙 | 温庭筠 | 唐 | 卒 866 | public-domain | S9 | 七言律诗 | 课外 · 唐诗 |
| ext-tang-060 | 菊花 | 元稹 | 唐 | 卒 831 | public-domain | S9 | 七绝 | 课外 · 唐诗 |
| ext-tang2-013 | 落花 | 李商隐 | 唐 | 卒 858 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-hanwei-001 | 蒿里行 | 曹操 | 汉魏六朝 | 卒 220 | public-domain | S9 | 五古 | 课外 · 汉魏六朝 |
| ext-songci-041 | 虞美人·听雨 | 蒋捷 | 宋 | 卒 1305 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci-048 | 虞美人·寄公度 | 舒亶 | 宋 | 卒 1104 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-tang2-158 | 虢国夫人 | 杜甫 | 唐 | 卒 770 | public-domain | S9 | 七言绝句 | 课外 · 唐诗 |
| ext-tang2-145 | 蜀先主庙 | 刘禹锡 | 唐 | 卒 842 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-tang2-005 | 蝉 | 李商隐 | 唐 | 卒 858 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-songci-002 | 蝶恋花·伫倚危楼风细细 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci-007 | 蝶恋花·庭院深深深几许 | 欧阳修 | 宋 | 卒 1072 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci-012 | 蝶恋花·春景 | 苏轼 | 宋 | 卒 1101 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci-004 | 蝶恋花·槛菊愁烟兰泣露 | 晏殊 | 宋 | 卒 1055 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci-034 | 蝶恋花·送春 | 朱淑真 | 宋 | 年代上限 1279 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-tang-059 | 行宫 | 元稹 | 唐 | 卒 831 | public-domain | S9 | 五绝 | 课外 · 唐诗 |
| ext-tang2-108 | 行经华阴 | 崔颢 | 唐 | 卒 754 | public-domain | S9 | 七言律诗 | 课外 · 唐诗 |
| ext-hanwei-029 | 行行重行行 | 佚名 | 汉魏六朝 | 年代上限 581 | public-domain | S9 | 五古 | 课外 · 汉魏六朝 |
| ext-tang2-206 | 行路难三首 一 | 李白 | 唐 | 卒 762 | public-domain | S9 | 乐府 | 课外 · 唐诗 |
| ext-tang2-208 | 行路难三首 三 | 李白 | 唐 | 卒 762 | public-domain | S9 | 乐府 | 课外 · 唐诗 |
| ext-tang2-207 | 行路难三首 二 | 李白 | 唐 | 卒 762 | public-domain | S9 | 乐府 | 课外 · 唐诗 |
| ext-tang-058 | 西塞山怀古 | 刘禹锡 | 唐 | 卒 842 | public-domain | S9 | 七律 | 课外 · 唐诗 |
| ext-songci2-063 | 西平乐·尽日凭高目脉 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-tang2-038 | 西施咏 | 王维 | 唐 | 卒 761 | public-domain | S9 | 五言古诗 | 课外 · 唐诗 |
| ext-songci2-019 | 西江月·凤额绣帘高卷 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci-033 | 西江月·阻风山峰下 | 张孝祥 | 宋 | 卒 1170 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-tang2-175 | 观公孙大娘弟子舞劒器行 | 杜甫 | 唐 | 卒 770 | public-domain | S9 | 唐诗 | 课外 · 唐诗 |
| ext-songci-032 | 诉衷情·当年万里觅封侯 | 陆游 | 宋 | 卒 1210 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-hanwei-012 | 读山海经十三首·其十 | 陶渊明 | 汉魏六朝 | 卒 427 | public-domain | S9 | 五古 | 课外 · 汉魏六朝 |
| ext-tang2-048 | 谒衡岳庙遂宿岳寺题门楼 | 韩愈 | 唐 | 卒 824 | public-domain | S9 | 七言古诗 | 课外 · 唐诗 |
| ext-tang2-186 | 谷口书斋寄杨补阙 | 钱起 | 唐 | 卒 782 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-tang2-133 | 贫女 | 秦韬玉 | 唐 | 年代上限 907 | public-domain | S9 | 七言律诗 | 课外 · 唐诗 |
| ext-tang2-065 | 贼平后送人北归 | 司空曙 | 唐 | 年代上限 907 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-tang2-189 | 贼退示官吏 | 元结 | 唐 | 卒 772 | public-domain | S9 | 五言古诗 | 课外 · 唐诗 |
| ext-tang2-077 | 赋得 | 刘长卿 | 唐 | 卒 790 | public-domain | S9 | 七言律诗 | 课外 · 唐诗 |
| ext-tang2-195 | 赋得暮雨送李胄 | 韦应物 | 唐 | 卒 792 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-tang2-137 | 赠内人 | 张祜 | 唐 | 卒 852 | public-domain | S9 | 七言绝句 | 课外 · 唐诗 |
| ext-tang2-053 | 赠别二首 一 | 杜牧 | 唐 | 卒 852 | public-domain | S9 | 唐诗 | 课外 · 唐诗 |
| ext-tang2-054 | 赠别二首 二 | 杜牧 | 唐 | 卒 852 | public-domain | S9 | 七言绝句 | 课外 · 唐诗 |
| ext-tang-065 | 赠别二首·其二 | 杜牧 | 唐 | 卒 852 | public-domain | S9 | 七绝 | 课外 · 唐诗 |
| ext-tang2-164 | 赠卫八处士 | 杜甫 | 唐 | 卒 770 | public-domain | S9 | 五言古诗 | 课外 · 唐诗 |
| ext-tang2-215 | 赠孟浩然 | 李白 | 唐 | 卒 762 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-hanwei-010 | 赠秀才入军·其十四 | 嵇康 | 汉魏六朝 | 卒 262 | public-domain | S9 | 四言 | 课外 · 汉魏六朝 |
| ext-tang-015 | 赠花卿 | 杜甫 | 唐 | 卒 770 | public-domain | S9 | 七绝 | 课外 · 唐诗 |
| ext-tang2-188 | 赠阙下裴舍人 | 钱起 | 唐 | 卒 782 | public-domain | S9 | 七言律诗 | 课外 · 唐诗 |
| ext-tang2-202 | 走马川行奉送出师西征 | 岑参 | 唐 | 卒 770 | public-domain | S9 | 七言古诗 | 课外 · 唐诗 |
| ext-shijing-020 | 越人歌 | 佚名 | 先秦 | 年代上限 公元前 200 | public-domain | S9 | 楚辞 | 课外 · 诗经楚辞 |
| ext-songci-006 | 踏莎行·小径红稀 | 晏殊 | 宋 | 卒 1055 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci-016 | 踏莎行·郴州旅舍 | 秦观 | 宋 | 卒 1100 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci-037 | 踏莎行·雪似梅花 | 吕本中 | 宋 | 卒 1145 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-tang2-201 | 轮台歌奉送封大夫出师西征 | 岑参 | 唐 | 卒 770 | public-domain | S9 | 七言古诗 | 课外 · 唐诗 |
| ext-tang2-042 | 辋川闲居赠裴秀才迪 | 王维 | 唐 | 卒 761 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-tang2-096 | 过香积寺 | 王维 | 唐 | 卒 761 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-songci2-023 | 迎新春·嶰管变青律帝 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-tang-043 | 近试上张水部 | 朱庆馀 | 唐 | 年代上限 907 | public-domain | S9 | 七绝 | 课外 · 唐诗 |
| ext-songci2-050 | 迷仙引·才过笄年初绾 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-tang2-131 | 送人东游 | 温庭筠 | 唐 | 卒 866 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-tang2-187 | 送僧归日本 | 钱起 | 唐 | 卒 782 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-tang-002 | 送别 | 王维 | 唐 | 卒 761 | public-domain | S9 | 五绝 | 课外 · 唐诗 |
| ext-songci2-015 | 送征衣·过韶阳 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-tang2-069 | 送方外上人 | 刘长卿 | 唐 | 卒 790 | public-domain | S9 | 五言绝句 | 课外 · 唐诗 |
| ext-tang2-162 | 送李少府贬峡中王少府贬长沙 | 高适 | 唐 | 卒 765 | public-domain | S9 | 七言律诗 | 课外 · 唐诗 |
| ext-tang2-095 | 送李端 | 卢纶 | 唐 | 卒 780 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-tang2-196 | 送杨氏女 | 韦应物 | 唐 | 卒 792 | public-domain | S9 | 五言古诗 | 课外 · 唐诗 |
| ext-tang2-238 | 送柴侍御 | 王昌龄 | 唐 | 卒 757 | public-domain | S9 | 七绝 | 课外 · 唐诗 |
| ext-tang2-044 | 送梓州李使君 | 王维 | 唐 | 卒 761 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-tang2-070 | 送灵澈上人 | 刘长卿 | 唐 | 卒 790 | public-domain | S9 | 五言绝句 | 课外 · 唐诗 |
| ext-tang2-035 | 送綦毋潜落第还乡 | 王维 | 唐 | 卒 761 | public-domain | S9 | 五言古诗 | 课外 · 唐诗 |
| ext-tang2-115 | 送陈章甫 | 李颀 | 唐 | 卒 751 | public-domain | S9 | 七言古诗 | 课外 · 唐诗 |
| ext-tang-030 | 送魏万之京 | 李颀 | 唐 | 卒 751 | public-domain | S9 | 七律 | 课外 · 唐诗 |
| ext-tang-054 | 逢雪宿芙蓉山主人 | 刘长卿 | 唐 | 卒 790 | public-domain | S9 | 五绝 | 课外 · 唐诗 |
| ext-tang2-055 | 遣怀 | 杜牧 | 唐 | 卒 852 | public-domain | S9 | 七言绝句 | 课外 · 唐诗 |
| ext-tang2-029 | 遣悲怀三首 一 | 元稹 | 唐 | 卒 831 | public-domain | S9 | 七言律诗 | 课外 · 唐诗 |
| ext-tang2-031 | 遣悲怀三首 三 | 元稹 | 唐 | 卒 831 | public-domain | S9 | 七言律诗 | 课外 · 唐诗 |
| ext-tang2-030 | 遣悲怀三首 二 | 元稹 | 唐 | 卒 831 | public-domain | S9 | 七言律诗 | 课外 · 唐诗 |
| ext-tang2-224 | 郡斋雨中与诸文士燕集 | 韦应物 | 唐 | 卒 792 | public-domain | S9 | 五言古诗 | 课外 · 唐诗 |
| ext-tang2-043 | 酬张少府 | 王维 | 唐 | 卒 761 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-tang2-191 | 酬程延秋夜即事见赠 | 韩翃 | 唐 | 卒 788 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-tang2-103 | 酬郭给事 | 王维 | 唐 | 卒 761 | public-domain | S9 | 七言律诗 | 课外 · 唐诗 |
| ext-songci-022 | 醉花阴·薄雾浓云愁永昼 | 李清照 | 宋 | 卒 1155 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci2-054 | 采莲令·月华收云淡霜 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-shijing-006 | 采葛 | 佚名 | 先秦 | 年代上限 公元前 476 | public-domain | S9 | 四言 | 课外 · 诗经楚辞 |
| ext-hanwei-023 | 重别周尚书 | 庾信 | 汉魏六朝 | 卒 581 | public-domain | S9 | 五绝 | 课外 · 汉魏六朝 |
| ext-hanwei-007 | 野田黄雀行 | 曹植 | 汉魏六朝 | 卒 232 | public-domain | S9 | 五古 | 课外 · 汉魏六朝 |
| ext-tang2-178 | 金缕衣 | 不详 | 唐 | 年代上限 907 | public-domain | S9 | 乐府 | 课外 · 唐诗 |
| ext-songci2-042 | 金蕉叶·厌厌夜饮平阳 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-tang2-056 | 金谷园 | 杜牧 | 唐 | 卒 852 | public-domain | S9 | 七言绝句 | 课外 · 唐诗 |
| ext-tang2-022 | 金陵图 | 韦庄 | 唐 | 卒 910 | public-domain | S9 | 七言绝句 | 课外 · 唐诗 |
| ext-tang2-217 | 金陵酒肆留别 | 李白 | 唐 | 卒 762 | public-domain | S9 | 七言古诗 | 课外 · 唐诗 |
| ext-songci-031 | 钗头凤·红酥手 | 陆游 | 宋 | 卒 1210 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-tang2-227 | 长信怨 二 | 王昌龄 | 唐 | 卒 757 | public-domain | S9 | 唐诗 | 课外 · 唐诗 |
| ext-tang2-197 | 长安遇冯著 | 韦应物 | 唐 | 卒 792 | public-domain | S9 | 五言古诗 | 课外 · 唐诗 |
| ext-tang2-109 | 长干曲四首 一 | 崔颢 | 唐 | 卒 754 | public-domain | S9 | 乐府 | 课外 · 唐诗 |
| ext-tang2-110 | 长干曲四首 二 | 崔颢 | 唐 | 卒 754 | public-domain | S9 | 乐府 | 课外 · 唐诗 |
| ext-tang2-231 | 长干行二首 一 | 李白 | 唐 | 卒 762 | public-domain | S9 | 唐诗 | 课外 · 唐诗 |
| ext-tang2-229 | 长相思三首 一 | 李白 | 唐 | 卒 762 | public-domain | S9 | 乐府 | 课外 · 唐诗 |
| ext-tang2-230 | 长相思三首 二 | 李白 | 唐 | 卒 762 | public-domain | S9 | 乐府 | 课外 · 唐诗 |
| ext-tang-061 | 问刘十九 | 白居易 | 唐 | 卒 846 | public-domain | S9 | 五绝 | 课外 · 唐诗 |
| ext-tang-031 | 闺怨 | 王昌龄 | 唐 | 卒 757 | public-domain | S9 | 七绝 | 课外 · 唐诗 |
| ext-tang2-152 | 阁夜 | 杜甫 | 唐 | 卒 770 | public-domain | S9 | 唐诗 | 课外 · 唐诗 |
| ext-tang2-233 | 阙题 | 刘眘虚 | 唐 | 年代上限 907 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-hanwei-026 | 陇头歌辞·其三 | 佚名 | 汉魏六朝 | 年代上限 581 | public-domain | S9 | 四言 | 课外 · 汉魏六朝 |
| ext-tang-070 | 陇西行四首·其二 | 陈陶 | 唐 | 年代上限 907 | public-domain | S9 | 七绝 | 课外 · 唐诗 |
| ext-tang-035 | 除夜作 | 高适 | 唐 | 卒 765 | public-domain | S9 | 七绝 | 课外 · 唐诗 |
| ext-tang2-008 | 隋宫 | 李商隐 | 唐 | 卒 858 | public-domain | S9 | 七言律诗 | 课外 · 唐诗 |
| ext-tang2-138 | 集灵台二首 一 | 张祜 | 唐 | 卒 852 | public-domain | S9 | 七言绝句 | 课外 · 唐诗 |
| ext-tang2-139 | 集灵台二首 二 | 张祜 | 唐 | 卒 852 | public-domain | S9 | 七言绝句 | 课外 · 唐诗 |
| ext-tang-048 | 雨晴 | 王驾 | 唐 | 年代上限 907 | public-domain | S9 | 七绝 | 课外 · 唐诗 |
| ext-songci-001 | 雨霖铃·寒蝉凄切 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci2-007 | 雪梅香·景萧索危楼独 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-tang2-036 | 青溪 | 王维 | 唐 | 卒 761 | public-domain | S9 | 五言古诗 | 课外 · 唐诗 |
| ext-songci-018 | 青玉案·凌波不过横塘路 | 贺铸 | 宋 | 卒 1125 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-hanwei-030 | 青青河畔草 | 佚名 | 汉魏六朝 | 年代上限 581 | public-domain | S9 | 五古 | 课外 · 汉魏六朝 |
| ext-tang2-171 | 韦讽录事宅观曹将军画马图 | 杜甫 | 唐 | 卒 770 | public-domain | S9 | 七言古诗 | 课外 · 唐诗 |
| ext-tang2-006 | 韩碑 | 李商隐 | 唐 | 卒 858 | public-domain | S9 | 七言古诗 | 课外 · 唐诗 |
| ext-tang-066 | 题乌江亭 | 杜牧 | 唐 | 卒 852 | public-domain | S9 | 七绝 | 课外 · 唐诗 |
| ext-tang2-159 | 题大庾岭北驿 | 宋之问 | 唐 | 卒 712 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-tang2-240 | 题李凝幽居 | 贾岛 | 唐 | 卒 843 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-tang-044 | 题都城南庄 | 崔护 | 唐 | 年代上限 907 | public-domain | S9 | 七绝 | 课外 · 唐诗 |
| ext-tang-042 | 题金陵渡 | 张祜 | 唐 | 卒 852 | public-domain | S9 | 七绝 | 课外 · 唐诗 |
| ext-tang-051 | 题鹤林寺僧舍 | 李涉 | 唐 | 年代上限 907 | public-domain | S9 | 七绝 | 课外 · 唐诗 |
| ext-songci-044 | 风入松·听风听雨过清明 | 吴文英 | 宋 | 卒 1260 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-shijing-007 | 风雨 | 佚名 | 先秦 | 年代上限 公元前 476 | public-domain | S9 | 四言 | 课外 · 诗经楚辞 |
| ext-hanwei-027 | 饮马长城窟行 | 佚名 | 汉魏六朝 | 年代上限 581 | public-domain | S9 | 五古 | 课外 · 汉魏六朝 |
| ext-tang2-074 | 饯别王十一南游 | 刘长卿 | 唐 | 卒 790 | public-domain | S9 | 五言律诗 | 课外 · 唐诗 |
| ext-tang2-027 | 马嵬坡 | 郑畋 | 唐 | 卒 883 | public-domain | S9 | 七言绝句 | 课外 · 唐诗 |
| ext-songci2-029 | 鹤冲天·闲窗漏永月冷 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci-011 | 鹧鸪天·彩袖殷勤捧玉钟 | 晏几道 | 宋 | 卒 1110 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci-030 | 鹧鸪天·送人 | 辛弃疾 | 宋 | 卒 1207 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-songci-019 | 鹧鸪天·重过阊门万事非 | 贺铸 | 宋 | 卒 1125 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-shijing-010 | 鹿鸣 | 佚名 | 先秦 | 年代上限 公元前 476 | public-domain | S9 | 四言 | 课外 · 诗经楚辞 |
| ext-songci2-005 | 黄莺儿·园林晴昼春谁 | 柳永 | 宋 | 卒 1053 | public-domain | S9 | 词 | 课外 · 宋词 |
| ext-shijing-011 | 黍离 | 佚名 | 先秦 | 年代上限 公元前 476 | public-domain | S9 | 四言 | 课外 · 诗经楚辞 |
| mengziyize | 《孟子》一则 | 孟子 | 战国 | 卒 公元前 289 | public-domain | S3+S1b+S2 | 文言 | 高中 · 选修（2026起默写） |
| laozi8 | 《老子》八章 | 老子 | 先秦 | 卒 公元前 470 | public-domain | S3+S1b+S2 | 文言 | 高中 · 选择性必修上册 |
| lunyu12 | 《论语》十二章 | 佚名 | 先秦 | 年代上限 1900 | public-domain | S9+S1b+S2+S10 | 文言 | 高中 · 选择性必修上册 |
| shangshumihan | 上枢密韩太尉书 | 苏辙 | 宋 | 卒 1112 | public-domain | S3+S1b+S2 | 文言 | 高中 · 选修（2026起默写） |
| yuqishu | 与妻书 | 林觉民 | 清 | 卒 1911 | public-domain | S10 | 文言 | 高中 · 必修下册 |
| zhongyong | 中庸 | 佚名 | 先秦 | 年代上限 1900 | public-domain | S3+S1b+S2 | 文言 | 高中 · 选修（2026起默写） |
| linanchunyu | 临安春雨初霁 | 陆游 | 宋 | 卒 1210 | public-domain | S3+S1b+S2 | 七言 | 高中 · 选择性必修下册 |
| shufen | 书愤 | 陆游 | 宋 | 卒 1210 | public-domain | S3+S1b+S2 | 七言 | 高中 · 选择性必修中册 |
| wudailingguan | 五代史伶官传序 | 欧阳修 | 宋 | 卒 1072 | public-domain | S3+S1b+S2 | 文言 | 高中 · 选择性必修中册 |
| renjieburenrenzhixin | 人皆有不忍人之心 | 孟子 | 战国 | 卒 公元前 289 | public-domain | S10+S9+S3 | 文言 | 高中 · 选择性必修上册 |
| liuguolun | 六国论 | 苏洵 | 宋 | 卒 1066 | public-domain | S3+S1b+S2 | 文言 | 高中 · 必修下册 |
| lantingjixu | 兰亭集序 | 王羲之 | 晋 | 卒 361 | public-domain | S3+S1b+S2 | 文言 | 高中 · 选择性必修下册 |
| jianai | 兼爱 | 墨子 | 战国 | 年代上限 公元前 376 | public-domain | S10+S9+S3 | 文言 | 高中 · 选择性必修上册 |
| quanxue | 劝学 | 荀子 | 战国 | 卒 公元前 238 | public-domain | S3+S1b+S2 | 文言 | 高中 · 必修上册 |
| gudaishilun | 古代文论选段 | 佚名 | 先秦 | 年代上限 1927 | public-domain | S3+S1b+S2 | 文言 | 高中 · 选修（2026起默写） |
| shengshenman | 声声慢 | 李清照 | 宋 | 卒 1155 | public-domain | S3+S1b+S2 | 词 | 高中 · 必修上册 |
| daxue | 大学 | 佚名 | 先秦 | 年代上限 1900 | public-domain | S3+S1b+S2 | 文言 | 高中 · 选择性必修上册 |
| zilu-shizhe | 子路、曾皙、冉有、公西华侍坐 | 佚名 | 先秦 | 年代上限 1900 | public-domain | S3+S1b+S2 | 文言 | 高中 · 必修下册 |
| kongque | 孔雀东南飞 | 佚名 | 汉 | 年代上限 220 | public-domain | S10+S12 | 乐府 | 高中 · 选择性必修下册 |
| jishi-jiangfanjueyu | 季氏将伐颛臾 | 佚名 | 先秦 | 年代上限 1900 | public-domain | S3+S1b+S2 | 文言 | 高中 · 选修（2026起默写） |
| kezhi | 客至 | 杜甫 | 唐 | 卒 770 | public-domain | S3+S1b+S2 | 七言 | 高中 · 选择性必修下册 |
| jiangjinjiu | 将进酒 | 李白 | 唐 | 卒 762 | public-domain | S3+S1b+S2 | 乐府 | 高中 · 选择性必修上册 |
| quyuanliezhuan | 屈原列传 | 司马迁 | 西汉 | 卒 公元前 86 | public-domain | S3+S1b+S2 | 文言 | 高中 · 选择性必修中册 |
| shishuo | 师说 | 韩愈 | 唐 | 卒 824 | public-domain | S3+S1b+S2 | 文言 | 高中 · 必修上册 |
| paodingjienu | 庖丁解牛 | 庄子 | 战国 | 卒 公元前 286 | public-domain | S10+S9+S3 | 文言 | 高中 · 必修下册 |
| guiqulaixici | 归去来兮辞 | 陶潜 | 晋 | 卒 427 | public-domain | S3+S1b+S2 | 文言 | 高中 · 选择性必修下册 |
| guiyuantianju | 归园田居 | 陶潜 | 晋 | 卒 427 | public-domain | S3+S1b+S2 | 五言 | 高中 · 必修上册 |
| niannujiao-chibi | 念奴娇·赤壁怀古 | 苏轼 | 宋 | 卒 1101 | public-domain | S3+S1b+S2 | 词 | 高中 · 必修上册 |
| niannujiao-gudong | 念奴娇·过洞庭 | 张孝祥 | 宋 | 卒 1170 | public-domain | S3+S1b+S2 | 词 | 高中 · 必修下册 |
| yangzhousman | 扬州慢 | 姜夔 | 宋 | 卒 1221 | public-domain | S3+S1b+S2 | 词 | 高中 · 选择性必修下册 |
| baoranan | 报任安书 | 司马迁 | 西汉 | 卒 公元前 86 | public-domain | S3+S1b+S2 | 文言 | 高中 · 选择性必修中册 |
| niluonan | 拟行路难 | 鲍照 | 南朝宋 | 卒 466 | public-domain | S3+S1b+S2 | 杂言 | 高中 · 选择性必修下册 |
| chayangge | 插秧歌 | 杨万里 | 宋 | 卒 1206 | public-domain | S10+S9+S3 | 七言绝句 | 高中 · 必修上册 |
| wuyi | 无衣 | 佚名 | 先秦 | 年代上限 1900 | public-domain | S3+S1+S2 | 诗经 | 高中 · 选择性必修上册 |
| chunjianghuayue | 春江花月夜 | 张若虚 | 唐 | 卒 720 | public-domain | S3+S1b+S2 | 七言 | 高中 · 选择性必修上册 |
| wanghaichao | 望海潮 | 柳永 | 宋 | 卒 1053 | public-domain | S3+S1b+S2+S10 | 词 | 高中 · 选择性必修下册 |
| lipeng | 李凭箜篌引 | 李贺 | 唐 | 卒 816 | public-domain | S3+S1b+S2 | 七言 | 高中 · 选择性必修中册 |
| guizhixiang | 桂枝香·金陵怀古 | 王安石 | 宋 | 卒 1086 | public-domain | S3+S1b+S2 | 词 | 高中 · 必修下册 |
| mengyoutianmu | 梦游天姥吟留别 | 李白 | 唐 | 卒 762 | public-domain | S3+S1b+S2 | 乐府 | 高中 · 必修上册 |
| mang | 氓 | 佚名 | 先秦 | 年代上限 1900 | public-domain | S12+S10 | 诗经 | 高中 · 选择性必修下册 |
| yongyule | 永遇乐·京口北固亭怀古 | 辛弃疾 | 宋 | 卒 1207 | public-domain | S3+S1b+S2 | 词 | 高中 · 必修上册 |
| jiangchengzi-yimao | 江城子 | 苏轼 | 宋 | 卒 1101 | public-domain | S3+S1b+S2 | 词 | 高中 · 选择性必修上册 |
| shejiang | 涉江采芙蓉 | 佚名 | 汉 | 年代上限 1900 | public-domain | S3+S1b+S2 | 古诗 | 高中 · 必修上册 |
| youyuan | 游园 | 汤显祖 | 明 | 卒 1616 | public-domain | S10+S9+S3 | 曲 | 高中 · 必修下册 |
| tengwanggexu | 滕王阁序 | 王勃 | 唐 | 卒 676 | public-domain | S3+S1b+S2 | 文言 | 高中 · 选修（2026起默写） |
| zhihuwutuiqinshi | 烛之武退秦师 | 左丘明 | 先秦 | 卒 公元前 422 | public-domain | S10+S9+S3 | 文言 | 高中 · 必修下册 |
| yange-xing | 燕歌行 | 高适 | 唐 | 卒 765 | public-domain | S3+S1b+S2 | 乐府 | 高中 · 选择性必修中册 |
| pipaxing | 琵琶行 | 白居易 | 唐 | 卒 846 | public-domain | S3+S1b+S2 | 乐府 | 高中 · 必修上册 |
| dengyueyanglou | 登岳阳楼 | 杜甫 | 唐 | 卒 770 | public-domain | S3+S1b+S2 | 五言 | 高中 · 必修下册 |
| dengkuai-ge | 登快阁 | 黄庭坚 | 宋 | 卒 1105 | public-domain | S3+S1b+S2 | 七言 | 高中 · 选择性必修下册 |
| dengtaishan | 登泰山记 | 姚鼐 | 清 | 卒 1815 | public-domain | S3+S1b+S2 | 文言 | 高中 · 必修上册 |
| denggao | 登高 | 杜甫 | 唐 | 卒 770 | public-domain | S3+S1b+S2 | 七言 | 高中 · 必修上册 |
| duange | 短歌行 | 曹操 | 汉 | 卒 220 | public-domain | S3+S1b+S2 | 乐府 | 高中 · 必修上册 |
| shizhongshan | 石钟山记 | 苏轼 | 宋 | 卒 1101 | public-domain | S3+S1b+S2 | 文言 | 高中 · 选择性必修下册 |
| liyun | 礼运 | 佚名 | 先秦 | 年代上限 1900 | public-domain | S3+S1b+S2 | 文言 | 高中 · 选择性必修上册 |
| lisao | 离骚 | 屈原 | 战国 | 卒 公元前 278 | public-domain | S3+S1b+S2 | 骚体 | 高中 · 选择性必修下册 |
| zhongshu-guotuotuo | 种树郭橐驼传 | 柳宗元 | 唐 | 卒 819 | public-domain | S3+S1b+S2 | 文言 | 高中 · 选择性必修下册 |
| dasijianyishu | 答司马谏议书 | 王安石 | 宋 | 卒 1086 | public-domain | S3+S1b+S2 | 文言 | 高中 · 必修下册 |
| fuyi | 芣苢 | 佚名 | 先秦 | 年代上限 1900 | public-domain | S10+S9+S3 | 诗经 | 高中 · 必修上册 |
| sumuzhe | 苏幕遮 | 周邦彦 | 宋 | 卒 1121 | public-domain | S3+S1b+S2 | 词 | 高中 · 选择性必修下册 |
| suwuzhuan | 苏武传 | 班固 | 汉 | 卒 92 | public-domain | S10+S12 | 文言 | 高中 · 选择性必修中册 |
| pusaman-wentingyun | 菩萨蛮 | 温庭筠 | 唐 | 卒 866 | public-domain | S3+S1b+S2 | 词 | 高中 · 选择性必修下册 |
| pusaman-zaoxiang | 菩萨蛮·书江西造口壁 | 辛弃疾 | 宋 | 卒 1207 | public-domain | S3+S1b+S2 | 词 | 高中 · 必修上册 |
| yumeiren | 虞美人 | 李煜 | 南唐 | 卒 978 | public-domain | S3+S1b+S2 | 词 | 高中 · 必修上册 |
| shuxiang | 蜀相 | 杜甫 | 唐 | 卒 770 | public-domain | S3+S1b+S2 | 七言 | 高中 · 选择性必修下册 |
| shudaonan | 蜀道难 | 李白 | 唐 | 卒 762 | public-domain | S3+S1b+S2 | 乐府 | 高中 · 选择性必修下册 |
| jiantaishisi | 谏太宗十思疏 | 魏征 | 唐 | 卒 643 | public-domain | S3+S1b+S2 | 文言 | 高中 · 必修下册 |
| jianzhukeshu | 谏逐客书 | 李斯 | 秦 | 卒 公元前 208 | public-domain | S3+S1b+S2 | 文言 | 高中 · 必修下册 |
| hexinlao | 贺新郎 | 刘克庄 | 宋 | 卒 1269 | public-domain | S3+S1b+S2 | 词 | 高中 · 选择性必修下册 |
| chibifu | 赤壁赋 | 苏轼 | 宋 | 卒 1101 | public-domain | S3+S1b+S2 | 文言 | 高中 · 必修上册 |
| guoqinlun | 过秦论 | 贾谊 | 西汉 | 卒 公元前 168 | public-domain | S3+S1b+S2 | 文言 | 高中 · 选择性必修中册 |
| xiaoyaoyou | 逍遥游 | 庄子 | 战国 | 卒 公元前 286 | public-domain | S3+S1b+S2 | 文言 | 高中 · 选修（2026起默写） |
| jinse | 锦瑟 | 李商隐 | 唐 | 卒 858 | public-domain | S3+S1b+S2 | 七言 | 高中 · 选择性必修中册 |
| changting-songbei | 长亭送别 | 王实甫 | 元 | 年代上限 1340 | public-domain | S3+S1b+S2 | 曲 | 高中 · 选择性必修下册 |
| epenggongfu | 阿房宫赋 | 杜牧 | 唐 | 卒 852 | public-domain | S3+S1b+S2 | 文言 | 高中 · 必修下册 |
| chenqingbiao | 陈情表 | 李密 | 晋 | 卒 287 | public-domain | S3+S1b+S2 | 文言 | 高中 · 选择性必修下册 |
| qingyu-an | 青玉案·元夕 | 辛弃疾 | 宋 | 卒 1207 | public-domain | S3+S1b+S2 | 词 | 高中 · 必修上册 |
| jingnv | 静女 | 佚名 | 先秦 | 年代上限 1900 | public-domain | S3+S1+S2 | 诗经 | 高中 · 必修上册 |
| xiangjixuanzhi | 项脊轩志 | 归有光 | 明 | 卒 1571 | public-domain | S3+S1b+S2 | 文言 | 高中 · 选择性必修下册 |
| hongmenyan | 鸿门宴 | 司马迁 | 汉 | 卒 公元前 86 | public-domain | S10+S12 | 文言 | 高中 · 必修下册 |
| qiqiaoxian | 鹊桥仙 | 秦观 | 宋 | 卒 1100 | public-domain | S3+S1b+S2 | 词 | 高中 · 必修上册 |
| huanggangzhulouji | 黄冈竹楼记 | 王禹偁 | 宋 | 卒 1001 | public-domain | S3+S1b+S2 | 文言 | 高中 · 选修（2026起默写） |
| qihuanjinwen | 齐桓晋文之事 | 孟子 | 战国 | 卒 公元前 289 | public-domain | S10+S9+S3 | 文言 | 高中 · 必修下册 |

<!-- 台账结束 -->

## 公有领域论证

我国《著作权法》：自然人作品的保护期为作者终生及其死亡后**第五十年的 12 月 31 日**。
所以判定式只有一条——**作者卒年 ≤ 当前年 − 50**。

本仓 800 篇的卒年/年代证据全部存在篇目 frontmatter（678 篇记 `authorDied`，公元前为负数；
122 篇作者不详或生卒待考，用 `authorEraEnd` 记年代上限），作者总表见
[`data/authors.json`](data/authors.json)（209 位作者）。

本仓**最晚的卒年**是林觉民 1911 年（《与妻书》，保护期于 1961 年底届满）；秋瑾 1907 年（1957 年底届满）、
谭嗣同 1898 年亦在保护期外；作者不详或待考类的年代上限最晚为 1927，同样已远在保护期外。

仍在保护期内的现当代作家（例如冰心，1999 年卒，保护期至 2049-12-31）**不收录原文**，
登记在 `pending/INDEX.md`。

## 侵权通知

认为本仓某处侵犯了你的权利，请联系 **hi@diuci.com**，写明具体篇目与依据；
我们核实后下架、更正或取得授权。