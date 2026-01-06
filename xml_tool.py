from lxml import html
import requests

test_html="""
<div class="search-item-transition-FAa3Ce"><div class="w-full"><div data-testid="search-text-item" class="text-az7RWL"><a class="search-lIUYwC" href="http://m.toutiao.com/group/7591546748804399667/" target="_blank" rel="noreferrer noopener"><div class="w-full"><div class="flex items-center gap-8"><div class="search-item-OXK_4I"><div class="search-item-title-fLDLZw">平安人寿:推进高质量发展 构建“保险+服务”新生态_证券日报</div><div class="search-item-summary-uNyUB_">把握黄金发展期的机遇，关键在于找准契合需求变化的转型路径。平安人寿认为，随着居民收入水平提升与老龄化进程加快，寿险客户的需求已发生深刻变革——从传统的财务保障、财富增值，逐步升级为对多元化金融服务与高品质医疗养老服务的综合需求。但当前医疗和养老行业仍面临供给端结构性失衡、服务标准不完善、服务质量参差不齐等挑战，因此，构建“金融+服务”一体化解决方案成为行业突破的关键。
平安人寿依托中国平安集团“综合金融+医疗养老”战略，将“服务差异化”作为构建核心竞争力的关键抓手，形成应对行业变革的独特路径。
事实上，中国平安集团从多年前便开始布局医疗、养老生态，打造覆盖健康管理、疾病诊疗、养老护理的全链条服务体系，精准匹配保险客户的长期服务需求。依托这一生态优势，平安人寿聚焦客户核心诉求，持续优化产品设计与服务生态，推动保险的价值从“经济补偿”向“高品质生活服务链接器”延伸。
服务生态的升级与业务链条的拓展，离不开渠道体系的高效支撑。为让优质产品与服务精准触达消费者，平安人寿稳步推进渠道改革，并取得显著成效:2025年上半年，公司新业务价值大幅增长，背后正是渠道转型释放的增长动能。据介绍，该公司持续深化渠道多元化建设，推动代理人渠道...
</div></div></div><div class="search-item-footer-b0INFL"><img class="footer-icon-gsIPRB" src="https://p26-spider-image-sign.byteimg.com/isp-i18n-media/img/118f7a3625ad8ebbbc11d04f118d2e10~tplv-e9ol9do63j-thumbnail.jpeg?rk3s=feb11e32&amp;x-expires=1772895313&amp;x-signature=pIsTWVXXAd16wBFa13vhNV1OdoA%3D"><span class="footer-title-M1Yzgt">今日头条</span><span class="footer-citation-PN73AP">1</span></div></div></a></div></div><div class="w-full"><div data-testid="search-text-item" class="text-az7RWL"><a class="search-lIUYwC" href="http://m.toutiao.com/group/7497190464387564084/" target="_blank" rel="noreferrer noopener"><div class="w-full"><div class="flex items-center gap-8"><div class="search-item-OXK_4I"><div class="search-item-title-fLDLZw">13万亿的中国平安2025年一季报“双增”:营运利润稳增2.4%，寿险新业务价值劲增34.9%_每日经济新闻</div><div class="search-item-summary-uNyUB_">2019年11月，平安先于行业启动寿险改革，如今改革行至第6年，阶段性硕果显现。得益于持续深化"4渠道+3产品"战略，全面加强渠道建设，持续升级"保险+服务"方案，2025年第一季度，寿险及健康险业务新业务价值达成128.91亿元，同比增长34.9%;按标准保费计算的新业务价值率32.0%，同比上升10.4个百分点。
多渠道发展成效显著，通过持续深化转型，聚焦"做优、增优、育优"三优平台，代理人渠道新业务价值同比增长11.5%，代理人人均新业务价值同比增长14.0%;银保渠道新业务价值同比增长170.8%，坚持多元化布局，夯实网点标准化经营，加速打造绩优队伍;社区金融服务渠道新业务价值同比提升171.3%，已在93个城市铺设131个网点，组建近2.4万人的"三高"精英队伍，实现存续客户全缴次继续率同比提升0.5个百分点，客户经营价值持续突破。
中信证券分析，在银保市场大洗牌的背景下，平安将显著受益，预计公司银保业务市场份额仍然有巨大的提升空间，中长期目标应该和公司整体市场地位...
</div></div></div><div class="search-item-footer-b0INFL"><img class="footer-icon-gsIPRB" src="https://p26-spider-image-sign.byteimg.com/isp-i18n-media/img/118f7a3625ad8ebbbc11d04f118d2e10~tplv-e9ol9do63j-thumbnail.jpeg?rk3s=feb11e32&amp;x-expires=1772895313&amp;x-signature=pIsTWVXXAd16wBFa13vhNV1OdoA%3D"><span class="footer-title-M1Yzgt">今日头条</span><span class="footer-citation-PN73AP">2</span></div></div></a></div></div><div class="w-full"><div data-testid="search-text-item" class="text-az7RWL"><a class="search-lIUYwC" href="http://m.toutiao.com/group/7569601940259226153/" target="_blank" rel="noreferrer noopener"><div class="w-full"><div class="flex items-center gap-8"><div class="search-item-OXK_4I"><div class="search-item-title-fLDLZw">平安人寿总精算师孙汉杰:分红险的经营本质是一场“马拉松”，需关注长期收益_每日经济新闻</div><div class="search-item-summary-uNyUB_">在寿险产品预定利率下调的行业背景下，中国平安旗下平安寿险正加速分红险转型步伐，转型路径愈发清晰。近期公司披露的2025年三季报显示，平安寿险升级推出多款主力财富及养老类、保障类产品，进一步丰富分红产品体系并加强分红产品推动。
孙汉杰表示，长期规划上，公司将持续聚焦分红险业务;短期将围绕“好产品、好账户、好服务”三大方向，构建分红产品的独特竞争优势，全力推动分红业务落地。
孙汉杰介绍称，产品方面，平安人寿构建了以客户需求为导向的产品体系，推出御享分红终身寿和御享金越年金等新产品，持续丰富分红型终身寿险、分红年金产品，增加双被保险人等特色责任设计，同时采用“资负联动”模式提升分红产品竞争力。
账户方面，公司全面加强了分红账户的管理，打造全新的分红账户，依托中国平安的投资实力及机构投资者的优势，建立新分红账户的经营优势，致力于为客户提供有竞争力的分红收益。
服务方面，在平安集团医疗养老生态圈赋能下，打造“高品质康养社区、居家养老、臻享家医、私董保健医、御享国医”等服务，从单纯提供保险保障和财富管理，升级为向客户提供养老、医疗的综合解决方案。
在团队方面...
</div></div></div><div class="search-item-footer-b0INFL"><img class="footer-icon-gsIPRB" src="https://p26-spider-image-sign.byteimg.com/isp-i18n-media/img/118f7a3625ad8ebbbc11d04f118d2e10~tplv-e9ol9do63j-thumbnail.jpeg?rk3s=feb11e32&amp;x-expires=1772895313&amp;x-signature=pIsTWVXXAd16wBFa13vhNV1OdoA%3D"><span class="footer-title-M1Yzgt">今日头条</span><span class="footer-citation-PN73AP">3</span></div></div></a></div></div><div class="w-full"><div data-testid="search-text-item" class="text-az7RWL"><a class="search-lIUYwC" href="https://www.iesdouyin.com/share/video/7576276368327478607" target="_blank" rel="noreferrer noopener"><div class="w-full"><div class="flex items-center gap-8"><div class="search-item-OXK_4I"><div class="search-item-title-fLDLZw">工作 中 … …</div><div class="search-item-summary-uNyUB_">- 而新能源与科技赛道是另一个重要的配置方向，产品资金投向山东高速光伏、中广核海上风电等双碳政策受益项目，以及盈得工业气体等半导体、医疗刚需等领域。同时通过跟投黑石、KKR等全球的顶级投资机构，参与了海外AI、软件、医疗等高成长赛道，预期收益也能达到10%~12%。
- 在...
再来看看竞争优势，商业上的优异表现离不开平安强大的投资管理能力。截止2025年的6月，平安保险可投资资产规模超过了6.2万亿元，近十年来的平均净投资收益率也达到了5%，投资业绩持续稳健。
平安拥有国际化的投资团队，在全球市场有丰富的经验，团队的平均从业年限都超过了10年，熟悉各大类资产的运行规律，能够精准的把握投资机会。这种专业能力帮助产品实现超额收益的重要保障。
公司的风控体系也同样出色，平安建立了完善的风险管理制度，对投资标的实行严格的尽职调查和投后管理。在产品设计上又通过了多元化的配置，分散风险，确保资金的安全。平安的综合金融优势也成为产品增值，平安集团旗下的银行、证券、信托等子公司协同联动，为投资业务提供全方位的支持。这种生态优势是其他机构难以复制的核心竞争力。
</div></div></div><div class="search-item-footer-b0INFL"><img class="footer-icon-gsIPRB" src="https://p26-spider-image-sign.byteimg.com/isp-i18n-media/img/27422dd3ce8d2f41b45309e5aeca806b~tplv-e9ol9do63j-thumbnail.jpeg?rk3s=feb11e32&amp;x-expires=1772895313&amp;x-signature=tptdFSS6zglBw9XRwEx3Yx15lcA%3D"><span class="footer-title-M1Yzgt">抖音</span><span class="footer-citation-PN73AP">4</span></div></div></a></div></div><div class="w-full"><div data-testid="search-text-item" class="text-az7RWL"><a class="search-lIUYwC" href="http://m.toutiao.com/group/7545045460935852553/" target="_blank" rel="noreferrer noopener"><div class="w-full"><div class="flex items-center gap-8"><div class="search-item-OXK_4I"><div class="search-item-title-fLDLZw">专访中国平安郭晓涛:多渠道+分红险战略打造新增长曲线_21世纪经济报道</div><div class="search-item-summary-uNyUB_">事实上，去年以来，多家保险公司均宣布产品策略将向分红险转型，这一转变一方面是市场需求的反应，另一方面也是对当前宏观经济因素及监管政策的深刻解读。
近年来，国内长端利率中枢持续下行，险企投资端承压，保险公司利差损风险进一步加大，为防范利差损风险，监管多次发文要求下调人身险产品预定利率，在预定利率下调背景下，业内认为，拥有“保底+浮动”收益形态的分红险竞争力增强。与此同时，分红险产品风险共担、收益共享的产品特征也有助于保险公司降低利差损风险。
不过，随着产品预定利率仍在持续调降，从今年三季度开始，分红险的预定利率也将从2%进一步下调。据悉，中国平安目前已完成多款主力新产品的开发，并将于9月1日调整产品定价利率，调整后普通/分红/万能型预定利率上限不超过2.0%/1.75%/1.0%。
对于这一调整是否会影响产品竞争力，郭晓涛指出，预定利率的下调，虽然会让产品的回报率看似没有那么高，但是在持续往分红险转型的过程中，大家会发现平安分红险的结算利率还是非常有竞争力的。结算利率，第一是来自投资端的投资回报。只要平安的资负匹配做得好，投资回报做得好，就能让...
</div></div></div><div class="search-item-footer-b0INFL"><img class="footer-icon-gsIPRB" src="https://p26-spider-image-sign.byteimg.com/isp-i18n-media/img/118f7a3625ad8ebbbc11d04f118d2e10~tplv-e9ol9do63j-thumbnail.jpeg?rk3s=feb11e32&amp;x-expires=1772895313&amp;x-signature=pIsTWVXXAd16wBFa13vhNV1OdoA%3D"><span class="footer-title-M1Yzgt">今日头条</span><span class="footer-citation-PN73AP">5</span></div></div></a></div></div><div class="w-full"><div data-testid="search-text-item" class="text-az7RWL"><a class="search-lIUYwC" href="http://m.toutiao.com/group/7569601940259226153/" target="_blank" rel="noreferrer noopener"><div class="w-full"><div class="flex items-center gap-8"><div class="search-item-OXK_4I"><div class="search-item-title-fLDLZw">平安人寿总精算师孙汉杰:分红险的经营本质是一场“马拉松”，需关注长期收益_每日经济新闻</div><div class="search-item-summary-uNyUB_">在寿险产品预定利率下调的行业背景下，中国平安旗下平安寿险正加速分红险转型步伐，转型路径愈发清晰。近期公司披露的2025年三季报显示，平安寿险升级推出多款主力财富及养老类、保障类产品，进一步丰富分红产品体系并加强分红产品推动。
孙汉杰表示，长期规划上，公司将持续聚焦分红险业务;短期将围绕“好产品、好账户、好服务”三大方向，构建分红产品的独特竞争优势，全力推动分红业务落地。
孙汉杰介绍称，产品方面，平安人寿构建了以客户需求为导向的产品体系，推出御享分红终身寿和御享金越年金等新产品，持续丰富分红型终身寿险、分红年金产品，增加双被保险人等特色责任设计，同时采用“资负联动”模式提升分红产品竞争力。
账户方面，公司全面加强了分红账户的管理，打造全新的分红账户，依托中国平安的投资实力及机构投资者的优势，建立新分红账户的经营优势，致力于为客户提供有竞争力的分红收益。
服务方面，在平安集团医疗养老生态圈赋能下，打造“高品质康养社区、居家养老、臻享家医、私董保健医、御享国医”等服务，从单纯提供保险保障和财富管理，升级为向客户提供养老、医疗的综合解决方案。
在团队方面...
</div></div></div><div class="search-item-footer-b0INFL"><img class="footer-icon-gsIPRB" src="https://p3-spider-image-sign.byteimg.com/isp-i18n-media/img/118f7a3625ad8ebbbc11d04f118d2e10~tplv-e9ol9do63j-thumbnail.jpeg?rk3s=feb11e32&amp;x-expires=1772895312&amp;x-signature=i1qSdswpEWyPm6R2ZfHKPlzicvw%3D"><span class="footer-title-M1Yzgt">今日头条</span><span class="footer-citation-PN73AP">6</span></div></div></a></div></div><div class="w-full"><div data-testid="search-text-item" class="text-az7RWL"><a class="search-lIUYwC" href="https://xueqiu.com/7698659084/367957194" target="_blank" rel="noreferrer noopener"><div class="w-full"><div class="flex items-center gap-8"><div class="search-item-OXK_4I"><div class="search-item-title-fLDLZw">中国平安(601318.SH/02318.HK)投资价值评估报告(2025年12月) 基于财务数据，结合保险股“负债端价值创造-资产端风险收益-估值安全边际-业务转型潜力-风险抵御能力”五维分析框架，客观评...</div><div class="search-item-summary-uNyUB_">- 银保渠道：成为最大增长极，前三季度NBV同比暴增170.9%（摘要2），贡献寿险NBV的28.3%；合作银行扩展至头部股份行与城商行，定制化分红险产品（如“安颐尊享”）拉动银保保费同比+74...
3. 产品与服务生态：“保险+医养”闭环成型，差异化优势显著
- 产品结构：分红险占比提升至55%（2025Q3），预定利率1.75%（低于传统险存量利率），有效降低负债成本；保障型产品同步优化，“e生保”系列医疗险保费同比+2.6%，健康险合计保费1270亿元（摘要5），与医养服务深度绑定，70%寿险NBV由生态客户贡献（摘要2）。
- 医养服务落地：居家养老服务覆盖85城、近24万客户（摘要2），高端康养社区布局5城6个项目（上海“静安8号”入住率超90%），形成“居家+社区+机构”三级服务体系；健康管理服务覆盖1600万客户（摘要5），AI医生准确率93%，有效降低健康险赔付率12%，实现“服务降本+客户提价”双赢。
</div></div></div><div class="search-item-footer-b0INFL"><img class="footer-icon-gsIPRB" src="https://p3-spider-image-sign.byteimg.com/isp-i18n-media/img/66a0385375d14a67c4e2e722d615fe1a~tplv-e9ol9do63j-thumbnail.jpeg?rk3s=feb11e32&amp;x-expires=1772895312&amp;x-signature=YqL2yJhvzqiJy2ePr1UM9gjJN5s%3D"><span class="footer-title-M1Yzgt">雪球</span><span class="footer-citation-PN73AP">7</span></div></div></a></div></div><div class="w-full"><div data-testid="search-text-item" class="text-az7RWL"><a class="search-lIUYwC" href="https://xueqiu.com/1290568231/360611115" target="_blank" rel="noreferrer noopener"><div class="w-full"><div class="flex items-center gap-8"><div class="search-item-OXK_4I"><div class="search-item-title-fLDLZw">中国平安 深度研究投资报告:业绩高增破局，估值洼地凸显长期价值一、核心投资结论中国平安(601318.SH/02318....</div><div class="search-item-summary-uNyUB_">（一）核心主业：寿险及健康险——改革成效全面爆发
2025年前三季度实现NBV 357.24亿元，同比激增46.2%，新业务价值率提升至30.6%（+9.0pct），创近年同期新高。渠道转型呈现“双轮驱动”格局：银保渠道NBV同比增长170.9%，贡献35.1%的寿险NBV，依托国有行与优质股份行渠道实现“规模+价值”双升；代理人渠道人均NBV增长29.9%，“三优”策略推动队伍提质增效。医疗养老生态赋能显著，63%的个人客户享有生态服务，客均合同数3.38个、客均AUM 6.34万元，分别为普通客户的1.6倍、4.0倍，贡献近七成寿险NBV。
（四）生态布局：医疗养老——构筑差异化竞争壁垒
居家养老服务覆盖85个城市，近24万客户获得服务资格；高品质康养社区落地5城6个项目，上海“静安8号”已运营。合作网络实现国内百强医院、三甲医院100%覆盖，海外合作医疗机构超1300家，形成“到线、到店、到家、到企”的全场景服务体系。生态资源反哺...
</div></div></div><div class="search-item-footer-b0INFL"><img class="footer-icon-gsIPRB" src="https://p3-spider-image-sign.byteimg.com/isp-i18n-media/img/66a0385375d14a67c4e2e722d615fe1a~tplv-e9ol9do63j-thumbnail.jpeg?rk3s=feb11e32&amp;x-expires=1772895312&amp;x-signature=YqL2yJhvzqiJy2ePr1UM9gjJN5s%3D"><span class="footer-title-M1Yzgt">雪球</span><span class="footer-citation-PN73AP">8</span></div></div></a></div></div><div class="w-full"><div data-testid="search-text-item" class="text-az7RWL"><a class="search-lIUYwC" href="https://www.iesdouyin.com/share/video/7584001862282562854" target="_blank" rel="noreferrer noopener"><div class="w-full"><div class="flex items-center gap-8"><div class="search-item-OXK_4I"><div class="search-item-title-fLDLZw">保险 板块 回暖 ， 五家 龙头 各有千秋 # 财经 # 保险 # 涨 知识 # 抖音 知识 年终 大 赏</div><div class="search-item-summary-uNyUB_">中国人寿、中国平安、中国太保、新华保险、中国人保这五家上市险企三季度均交出亮眼成绩单，净利润、投资收益、新业务价值均有不俗表现，让不少人陷入纠结。其实不用过分纠结，今天用简洁的方式拆解每家的核心逻辑，帮你找到适配自己的选择，最后再说说行业共同要面对的风险。
- 中国平安
中国平安是综合金融全能王，核心优势在生态协同和科技赋能。它不只是保险巨头，还涵盖银行、投资等业务，抗风险能力更强。寿险和健康险新业务价值增长迅猛，产险业务品质持续提升，综合成本率不断优化。投资端胜在稳健，依托综合金融平台，资产配置更灵活。科技赋能是一大亮点，不管是营销还是核保、理赔，数字化水平都处于行业领先，客户粘性高。但业务板块庞大，整体增速相对单一，受限龙头稍缓。
中国太保是稳健派代表，以稳增长、高分红著称，特别适配保守型选手。营销队伍规模稳定，核心人力产能持续提升，产险在激烈竞争中依然实现效益优化。投资端同样稳健，收益稳定性强，盈利增速平稳，分红政策友好，但增长弹性相对不足。
保险行业发展高度依赖利率环境和监管政策，2025年业绩爆发得益于资本市场...
监管政策变化也可能影响企业产品定价和业务结构。</div></div></div><div class="search-item-footer-b0INFL"><img class="footer-icon-gsIPRB" src="https://p3-spider-image-sign.byteimg.com/isp-i18n-media/img/27422dd3ce8d2f41b45309e5aeca806b~tplv-e9ol9do63j-thumbnail.jpeg?rk3s=feb11e32&amp;x-expires=1772895312&amp;x-signature=kdtT36CwOWnfeKhafBFLwQNDZwc%3D"><span class="footer-title-M1Yzgt">抖音</span><span class="footer-citation-PN73AP">9</span></div></div></a></div></div><div class="w-full search-item-transition-appear-done search-item-transition-enter-done"><div data-testid="search-text-item" class="text-az7RWL"><a class="search-lIUYwC" href="http://finance.ce.cn/insurance1/scrollnews/202508/t20250827_2455601.shtml" target="_blank" rel="noreferrer noopener"><div class="w-full"><div class="flex items-center gap-8"><div class="search-item-OXK_4I"><div class="search-item-title-fLDLZw">中国平安上半年归母营运利润同比增长3.7% 寿险及健康险新业务价值大增39.8%_中国经济网——国家经济门户</div><div class="search-item-summary-uNyUB_">海外合作网络覆盖全球35个国家，超1300家海外医疗机构。
凭借海量数据、领先AI能力优化服务体验
据悉，平安的数据库沉淀30万亿字节数据，覆盖近2.47亿个人客户，积累超3.2万亿高质量文本语料，31万小时带标注的语音语料，超75亿图片语料，语音、语言、视觉大模型场景准确率领域内领先。
2025年上半年，平安大模型调用次数达8.18亿次，多元场景应用数超650个。平安借助AI与人工协同，缩短响应时间，提升服务精准度与质量，提供全天候7×24小时在线服务。2025年上半年，寿险保单秒级核保占比94%，闪赔占比59%。降低成本，通过流程自动化与智能技术，AI辅助人工显著降低服务成本。AI坐席服务量约8.82亿次，覆盖平安80%的客服总量。防范风险，通过风险数据分析前移和AI技术结合，从行为源头为客户有效降低信贷风险。上半年，平安产险反欺诈智能化理赔拦截减损64.4亿元。辅助销售，AI智能体赋能需求分析、个性化推荐、话术支持等，2025年上半年，辅助销售661.57亿元。平安构建“AI...
</div></div></div><div class="search-item-footer-b0INFL"><img class="footer-icon-gsIPRB" src="https://p3-spider-image-sign.byteimg.com/isp-i18n-media/img/db8061e36dd09868962dcd2cc3bbfe19~tplv-e9ol9do63j-thumbnail.jpeg?rk3s=feb11e32&amp;x-expires=1772895312&amp;x-signature=f5IT5B1moQVWDbd1YO2VjC%2BIQJU%3D"><span class="footer-title-M1Yzgt">中国经济网</span><span class="footer-citation-PN73AP">10</span></div></div></a></div></div></div>
"""

tree = html.fromstring(test_html)

# 提取url（XPath 示例）
a_list = tree.xpath('//a/@href')
print("Links:", a_list)

# 提取标题（XPath 示例）
title_list = tree.xpath('//a/div/div[1]/div/div[1]/text()')
print("Titles:", title_list)

# 提取网站名称（XPath 示例）
site_list = tree.xpath('//a/div/div[2]/span[1]/text()')
print("Websites:", site_list)

# 统计site出现的次数
site_count = {}
for site in site_list:
    if site in site_count:
        site_count[site] += 1
    else:
        site_count[site] = 1
print("Site Counts:", site_count)