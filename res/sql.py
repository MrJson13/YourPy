import re

def extract_err_messages(text):
    # 使用正则表达式提取所需内容
    pattern = r"err \+ '(.*?)' WHERE"
    matches = re.findall(pattern, text)

    # 返回提取的内容
    return matches

# 示例文本
text = """
---1. 验证RESPONSE_ID是否以16开头的8位数
UPDATE ato2024
SET err = err + 'RESPONSE_ID不是16开头的8位数;'
WHERE RESPONSE_ID NOT LIKE '16[0-9][0-9][0-9][0-9][0-9][0-9]';
---2. 验证STOREID为8位数或者15位数, 8位时与RESPONSE_ID相等
UPDATE ato2024
SET err = err + 'STOREID不是8位或15位数;'
WHERE LEN(STOREID) NOT IN (8, 15);

UPDATE ato2024
SET err = err + 'STOREID为8位数时，必须与RESPONSE_ID相等;'
WHERE LEN(STOREID) = 8 AND STOREID <> RESPONSE_ID;

---3. 验证LOCATION是否为‘城中店’或‘街边店’
UPDATE ato2024
SET err = err + 'LOCATION不合法;'
WHERE LOCATION NOT IN ('城中店', '街边店');
---4. 验证PROVINCE不含‘省’
UPDATE ato2024
SET err = err + 'PROVINCE含有‘省’;'
WHERE PROVINCE LIKE '%省%';
---5. 验证CITY不含‘市’
UPDATE ato2024
SET err = err + 'CITY含有‘市’;'
WHERE CITY LIKE '%市%';
---6. 验证CHANNEL是否为指定值
UPDATE ato2024
SET err = err + 'CHANNEL值不正确;'
WHERE CHANNEL NOT IN ('汽车快修店', '汽车轮胎专卖店', '汽车美容服务店', '汽车修理厂', '汽车美容维修一体店');
---7. 验证LSY为大于0的数字
--UPDATE ato2024 SET err = err + 'LSY值不合法;' WHERE ISNUMERIC(LSY) = 0 OR LSY = '0';
---8. 验证LSZ为大于0的数字
--UPDATE ato2024 SET err = err + 'LSZ值不合法;' WHERE ISNUMERIC(LSZ) = 0 OR LSZ = '0';
---9. 验证MALL_NO只能为数字
UPDATE ato2024
SET err = err + 'MALL_NO不是数字;'
WHERE STATUS='是' and MALL_NO<>'' and ISNUMERIC(MALL_NO) = 0;
---10. LOCATION和MALL_STATUS的联合验证
UPDATE ato2024
SET err = err + 'MALL_STATUS不符合要求;'
WHERE STATUS='是' and (LOCATION = '街边店' AND MALL_STATUS <>'')
OR (LOCATION = '城中店' AND MALL_STATUS NOT IN ('正常营业', '重复', '装修', '无符合普查要求店面', '关闭', '不存在', '暂停营业', '其他'));

---11. LOCATION和MALL_TYPE的联合验证
UPDATE ato2024
SET err = err + 'MALL_TYPE不符合要求;'
WHERE STATUS='是' and (LOCATION = '街边店' AND MALL_TYPE <>'')
OR (LOCATION = '城中店' AND MALL_TYPE NOT IN ('办公楼', '超市', 'IT城', '综合家电城', '综合城', '眼镜城', '手机城', '摄影器材城', '汽配城', '建材城', '购物中心/百货商场', '其他'));
---12. LOCATION和MALL_AREA的联合验证
UPDATE ato2024
SET err = err + 'MALL_AREA不符合要求;'
WHERE STATUS='是' and (LOCATION = '街边店' AND MALL_AREA <>'')
OR (LOCATION = '城中店' AND MALL_AREA NOT IN ('<1000平米', '1000-2000平米', '2001-3000平米', '>3000平米'));
---13. STATUS只能等于'是'或者'否'
UPDATE ato2024
SET err = err + 'STATUS不合法;'
WHERE STATUS NOT IN ('是', '否');
---14. STATUS和CLOSED_REASON的联合验证
UPDATE ato2024
SET err = err + 'CLOSED_REASON不符合要求;'
WHERE (STATUS = '是' AND CLOSED_REASON <>'')
OR (STATUS = '否' AND CLOSED_REASON NOT IN ('搬迁；', '未找到/无此店/不存在；', '撤店；', '店面装修；', '无调查产品；', '临时关门或锁门；', '汽车渠道配件店', '办公地址', '汽车4S店', '500平米以下汽车渠道旧产品陈列数量不足5个', '换店', '重复门店-录入对应重店编号', '郊区郊县非规定执行乡镇-录入具体乡镇名称', '非指定执行渠道-录入具体渠道', '其他-开放录入；'));
---15. CLOSED_REASON和OTHER_RC的联合验证
UPDATE ato2024
SET err = err + 'OTHER_RC与CLOSED_REASON不匹配;'
WHERE (CLOSED_REASON = '换店' AND LEN(OTHER_RC) <> 8)
OR (CLOSED_REASON = '重复门店-录入对应重店编号' AND LEN(OTHER_RC) <> 15)
OR (CLOSED_REASON IN ('郊区郊县非规定执行乡镇-录入具体乡镇名称', '非指定执行渠道-录入具体渠道', '其他-开放录入；') AND OTHER_RC ='')
OR (OTHER_RC <>'' AND CLOSED_REASON NOT IN ('换店', '重复门店-录入对应重店编号', '郊区郊县非规定执行乡镇-录入具体乡镇名称', '非指定执行渠道-录入具体渠道', '其他-开放录入；'));

---16. STATUS和BUZ_AREA的联合验证
UPDATE ato2024
SET err = err + 'BUZ_AREA不符合要求;'
WHERE (STATUS = '否' AND BUZ_AREA <>'')
OR (STATUS = '是' AND BUZ_AREA NOT IN ('1-3平米', '4-10平米', '11-20平米', '21-50平米', '51-100平米', '101-300平米', '301-500平米', '501-1000平米', '>1000 平米'))
OR (STATUS = '是' AND CHANNEL = '汽车修理厂' AND BUZ_AREA NOT IN ('501-1000平米', '>1000 平米'))
OR (STATUS = '是' AND CHANNEL = '汽车美容维修一体店' AND CHAINNAM NOT IN ('月福', '新焦点爱义行', '精典汽车', '新奇特') AND BUZ_AREA NOT IN ('501-1000平米', '>1000 平米'));
---17. STATUS和EMPLOYEE_NO的联合验证
UPDATE ato2024
SET err = err + 'EMPLOYEE_NO不符合要求;'
WHERE (STATUS = '否' AND EMPLOYEE_NO <>'')
OR (STATUS = '是' AND (ISNUMERIC(EMPLOYEE_NO) = 0 OR EMPLOYEE_NO = 0));
---18. STATUS和SCANNERNPOS的联合验证
UPDATE ato2024
SET err = err + 'SCANNERNPOS不符合要求;'
WHERE (STATUS = '否' AND SCANNERNPOS <>'')
OR (STATUS = '是' AND SCANNERNPOS NOT IN ('有', '没有'));
---19. STATUS和AC_RECO的联合验证
UPDATE ato2024
SET err = err + 'AC_RECO不符合要求;'
WHERE (STATUS = '否' AND AC_RECO <>'')
OR (STATUS = '是' AND AC_RECO NOT IN ('人工', '电子'));
---20. STATUS和PICCNT的联合验证
UPDATE ato2024
SET err = err + 'PICCNT不符合要求;'
WHERE (STATUS = '否' AND PICCNT <>'')
OR (STATUS = '是' AND PICCNT <> '是');

---21. STATUS和CATE_LUBNO的联合验证
UPDATE ato2024
SET err = err + 'CATE_LUBNO不符合要求;'
WHERE (STATUS = '否' AND CATE_LUBNO <>'')
OR (STATUS = '是' AND (ISNUMERIC(CATE_LUBNO) = 0 AND CATE_LUBNO <>''));
---22. STATUS和CATE_TIRENO的联合验证
UPDATE ato2024
SET err = err + 'CATE_TIRENO不符合要求;'
WHERE (STATUS = '否' AND CATE_TIRENO <>'')
OR (STATUS = '是' AND (ISNUMERIC(CATE_TIRENO) = 0 AND CATE_TIRENO <>''))
OR (STATUS = '是' AND CATE_LUBNO ='' AND CATE_TIRENO ='');
---23. STATUS和TIRES_VIS的联合验证
UPDATE ato2024
SET err = err + 'TIRES_VIS不符合要求;'
WHERE (STATUS = '否' AND TIRES_VIS <>'')
OR (STATUS = '是' AND CATE_TIRENO = '0' AND TIRES_VIS <> '否')
OR (STATUS = '是' AND ISNUMERIC(CATE_TIRENO) = 1 AND 0+CATE_TIRENO > 0 AND TIRES_VIS NOT IN ('否', '是'))
OR (STATUS = '是' AND CATE_TIRENO ='' AND TIRES_VIS <>'');
---24. STATUS和LUB_VIS的联合验证
UPDATE ato2024
SET err = err + 'LUB_VIS不符合要求;'
WHERE (STATUS = '否' AND LUB_VIS <>'')
OR (STATUS = '是' AND CATE_LUBNO = '0' AND LUB_VIS <> '否')
OR (STATUS = '是' AND ISNUMERIC(CATE_TIRENO) = 1 AND 0+CATE_LUBNO > 0 AND LUB_VIS NOT IN ('否', '是'))
OR (STATUS = '是' AND CATE_LUBNO ='' AND LUB_VIS <>'');
---25. STATUS和AUTO_PRODX的联合验证
UPDATE ato2024
SET err = err + 'AUTO_PRODX不符合要求;'
WHERE (STATUS = '否' AND AUTO_PRODX <>'')
OR (STATUS = '是' AND AUTO_PRODX NOT LIKE '%蓄电池产品%' AND AUTO_PRODX NOT LIKE '%扒胎机产品%' AND AUTO_PRODX NOT LIKE '%四轮定位仪%' AND AUTO_PRODX NOT LIKE '%以上都没有%');
---26. STATUS和ENG_REP的联合验证
UPDATE ato2024
SET err = err + 'ENG_REP不符合要求;'
WHERE (STATUS = '否' AND ENG_REP <>'')
OR (STATUS = '是' AND ENG_REP NOT IN ('能', '不能'));
---27. STATUS和MET_PAINT的联合验证
UPDATE ato2024
SET err = err + 'MET_PAINT不符合要求;'
WHERE (STATUS = '否' AND MET_PAINT <>'')
OR (STATUS = '是' AND MET_PAINT NOT IN ('能', '不能'));
---28. STATUS和MEC_NO的联合验证
UPDATE ato2024
SET err = err + 'MEC_NO不符合要求;'
WHERE (STATUS = '否' AND MEC_NO <>'')
OR (STATUS = '是' AND (ISNUMERIC(MEC_NO) = 0 OR MEC_NO < 0));
---29. STATUS和CWASH_NO的联合验证
UPDATE ato2024
SET err = err + 'CWASH_NO不符合要求;'
WHERE (STATUS = '否' AND CWASH_NO <>'')
OR (STATUS = '是' AND (ISNUMERIC(CWASH_NO) = 0 OR CWASH_NO < 0));
---30. STATUS和REP_STA的联合验证
UPDATE ato2024
SET err = err + 'REP_STA不符合要求;'
WHERE (STATUS = '否' AND REP_STA <>'')
OR (STATUS = '是' AND REP_STA NOT IN ('有', '没有'));

---31. STATUS和MAIN_STA的联合验证
UPDATE ato2024
SET err = err + 'MAIN_STA不符合要求;'
WHERE (STATUS = '否' AND MAIN_STA <>'')
OR (STATUS = '是' AND MAIN_STA NOT IN ('是', '否'));
---32. STATUS和CWASH_PIC的联合验证
UPDATE ato2024
SET err = err + 'CWASH_PIC不符合要求;'
WHERE (STATUS = '否' AND CWASH_PIC <>'')
OR (STATUS = '是' AND CWASH_PIC NOT IN ('是', '否'));
---33. REP_STA和ENER_PIC的联合验证
UPDATE ato2024
SET err = err + 'ENER_PIC不符合要求;'
WHERE (REP_STA = '有' AND ENER_PIC NOT IN ('是', '否'))
OR (REP_STA = '没有' AND ENER_PIC <> '' );
---34. STATUS和TIRE_SELLX的联合验证
UPDATE ato2024
SET err = err + 'TIRE_SELLX不符合要求;'
WHERE (STATUS = '否' AND TIRE_SELLX <>'')
OR (STATUS = '是' AND CATE_TIRENO ='' AND TIRE_SELLX <>'')
OR (STATUS = '是' AND CATE_TIRENO <>'' AND TIRE_SELLX NOT LIKE '%防爆胎%' AND TIRE_SELLX NOT LIKE '%静音海绵轮胎%' AND TIRE_SELLX NOT LIKE '%自修复轮胎%' AND TIRE_SELLX NOT LIKE '%以上都没有%')
OR (TIRE_SELLX LIKE '%以上都没有%' AND TIRE_SELLX <> '以上都没有;');
---35. STATUS和HIEN_AUTOX的联合验证
UPDATE ato2024
SET err = err + 'HIEN_AUTOX不符合要求;'
WHERE (STATUS = '否' AND HIEN_AUTOX <>'')
OR (STATUS = '是' AND CHANNEL <> '汽车修理厂' AND HIEN_AUTOX <> '不是高端汽车品牌修理厂;')
OR (STATUS = '是' AND HIEN_AUTOX ='');
---36. STATUS和REPCRE的联合验证
UPDATE ato2024
SET err = err + 'REPCRE不符合要求;'
WHERE (STATUS = '否' AND REPCRE <>'')
OR (STATUS = '是' AND CHANNEL = '汽车修理厂' AND REPCRE NOT IN ('一级', '二级', '店家拒绝回答'))
OR (STATUS = '是' AND CHANNEL <> '汽车修理厂' AND REPCRE NOT IN ('一级', '二级', '三级', '没有资质', '店家拒绝回答'));
---37. STATUS和LUB_BRAX的联合验证
UPDATE ato2024
SET err = err + 'LUB_BRAX不符合要求;'
WHERE (STATUS = '否' AND LUB_BRAX <>'')
OR (STATUS = '是' AND LUB_BRAX ='')
OR (LUB_BRAX LIKE '%没有%' AND LUB_BRAX <> '没有;');
---38. STATUS和LUB_TYPE的联合验证
UPDATE ato2024
SET err = err + 'LUB_TYPE不符合要求;'
WHERE (STATUS = '否' AND LUB_TYPE <>'')
OR (STATUS = '是' AND LUB_TYPE ='')
OR (LUB_TYPE LIKE '%以上都不是%' AND LUB_TYPE <> '以上都不是');
---39. STATUS和AUTH_TIREX的联合验证
UPDATE ato2024
SET err = err + 'AUTH_TIREX不符合要求;'
WHERE (STATUS = '否' AND AUTH_TIREX<>'')
OR (STATUS = '是' AND AUTH_TIREX ='')
OR (AUTH_TIREX LIKE '%不是轮胎授权店铺;%' AND AUTH_TIREX <> '不是轮胎授权店铺;');
---40. AUTH_TIREX和MICHELIN_LEV的联合验证
UPDATE ato2024
SET err = err + 'MICHELIN_LEV不符合要求;'
WHERE (AUTH_TIREX LIKE '%米其林 / MICHELIN%' AND MICHELIN_LEV NOT IN ('一类店', '三类店', '二类店'))
OR (AUTH_TIREX NOT LIKE '%米其林 / MICHELIN%' AND MICHELIN_LEV <>'')
OR (MICHELIN_LEV IN ('一类店', '三类店', '二类店') AND AUTH_TIREX NOT LIKE '%米其林 / MICHELIN%');

---41. AUTH_TIREX和BRIDGESTONE_LEV的联合验证
UPDATE ato2024
SET err = err + 'BRIDGESTONE_LEV不符合要求;'
WHERE (AUTH_TIREX LIKE '%普利司通 / BRIDGESTONE%' AND BRIDGESTONE_LEV NOT IN ('一类店', '三类店', '二类店'))
OR (AUTH_TIREX NOT LIKE '%普利司通 / BRIDGESTONE%' AND BRIDGESTONE_LEV <>'')
OR (BRIDGESTONE_LEV IN ('一类店', '三类店', '二类店') AND AUTH_TIREX NOT LIKE '%普利司通 / BRIDGESTONE%');
---42. AUTH_TIREX和GOODYEAR_LEV的联合验证
UPDATE ato2024
SET err = err + 'GOODYEAR_LEV不符合要求;'
WHERE (AUTH_TIREX LIKE '%固特异 / GOODYEAR%' AND GOODYEAR_LEV NOT IN ('一类店', '三类店', '二类店'))
OR (AUTH_TIREX NOT LIKE '%固特异 / GOODYEAR%' AND GOODYEAR_LEV <>'')
OR (GOODYEAR_LEV IN ('一类店', '三类店', '二类店') AND AUTH_TIREX NOT LIKE '%固特异 / GOODYEAR%');
---43. AUTH_TIREX和KUMHO_LEV的联合验证
UPDATE ato2024
SET err = err + 'KUMHO_LEV不符合要求;'
WHERE (AUTH_TIREX LIKE '%锦湖 / KUMHO%' AND KUMHO_LEV NOT IN ('一类店', '三类店', '二类店'))
OR (AUTH_TIREX NOT LIKE '%锦湖 / KUMHO%' AND KUMHO_LEV <>'')
OR (KUMHO_LEV IN ('一类店', '三类店', '二类店') AND AUTH_TIREX NOT LIKE '%锦湖 / KUMHO%');
---44. AUTH_TIREX和YOKOHAMA_LEV的联合验证
UPDATE ato2024
SET err = err + 'YOKOHAMA_LEV不符合要求;'
WHERE (AUTH_TIREX LIKE '%优科豪马 / YOKOHAMA%' AND YOKOHAMA_LEV NOT IN ('一类店', '三类店', '二类店'))
OR (AUTH_TIREX NOT LIKE '%优科豪马 / YOKOHAMA%' AND YOKOHAMA_LEV <>'')
OR (YOKOHAMA_LEV IN ('一类店', '三类店', '二类店') AND AUTH_TIREX NOT LIKE '%优科豪马 / YOKOHAMA%');
---45. AUTH_TIREX和HANKOOK_LEV的联合验证
UPDATE ato2024
SET err = err + 'HANKOOK_LEV不符合要求;'
WHERE (AUTH_TIREX LIKE '%韩泰 / HANKOOK%' AND HANKOOK_LEV NOT IN ('一类店', '二类店'))
OR (AUTH_TIREX NOT LIKE '%韩泰 / HANKOOK%' AND HANKOOK_LEV <>'')
OR (HANKOOK_LEV IN ('一类店', '二类店') AND AUTH_TIREX NOT LIKE '%韩泰 / HANKOOK%');
---46. AUTH_TIREX和DUNLOP_LEV的联合验证
UPDATE ato2024
SET err = err + 'DUNLOP_LEV不符合要求;'
WHERE (AUTH_TIREX LIKE '%邓禄普 / DUNLOP%' AND DUNLOP_LEV NOT IN ('一类店', '三类店', '二类店'))
OR (AUTH_TIREX NOT LIKE '%邓禄普 / DUNLOP%' AND DUNLOP_LEV <>'')
OR (DUNLOP_LEV IN ('一类店', '三类店', '二类店') AND AUTH_TIREX NOT LIKE '%邓禄普 / DUNLOP%');
---47. AUTH_TIREX和PIRELLI_LEV的联合验证
UPDATE ato2024
SET err = err + 'PIRELLI_LEV不符合要求;'
WHERE (AUTH_TIREX LIKE '%倍耐力 / PIRELLI%' AND PIRELLI_LEV NOT IN ('一类店', '三类店', '二类店'))
OR (AUTH_TIREX NOT LIKE '%倍耐力 / PIRELLI%' AND PIRELLI_LEV <>'')
OR (PIRELLI_LEV IN ('一类店', '三类店', '二类店') AND AUTH_TIREX NOT LIKE '%倍耐力 / PIRELLI%');
---48. AUTH_TIREX和GITI_LEV的联合验证
UPDATE ato2024
SET err = err + 'GITI_LEV不符合要求;'
WHERE (AUTH_TIREX LIKE '%佳通 / GITI%' AND GITI_LEV NOT IN ('一类店', '二类店'))
OR (AUTH_TIREX NOT LIKE '%佳通 / GITI%' AND GITI_LEV <>'')
OR (GITI_LEV IN ('一类店', '二类店') AND AUTH_TIREX NOT LIKE '%佳通 / GITI%');
---49. AUTH_TIREX和COOPER_LEV的联合验证
UPDATE ato2024
SET err = err + 'COOPER_LEV不符合要求;'
WHERE (AUTH_TIREX LIKE '%固铂 / COOPER%' AND COOPER_LEV NOT IN ('一类店', '二类店'))
OR (AUTH_TIREX NOT LIKE '%固铂 / COOPER%' AND COOPER_LEV <>'')
OR (COOPER_LEV IN ('一类店', '二类店') AND AUTH_TIREX NOT LIKE '%固铂 / COOPER%');
---50. AUTH_TIREX和MAS_LEV的联合验证
UPDATE ato2024
SET err = err + 'MAS_LEV不符合要求;'
WHERE (AUTH_TIREX LIKE '%玛吉斯 / MAXXIS%' AND MAS_LEV NOT IN ('一类店', '三类店', '二类店'))
OR (AUTH_TIREX NOT LIKE '%玛吉斯 / MAXXIS%' AND MAS_LEV <>'')
OR (MAS_LEV IN ('一类店', '三类店', '二类店') AND AUTH_TIREX NOT LIKE '%玛吉斯 / MAXXIS%');

---51. AUTH_TIREX和CONTINENTAL_LEV的联合验证
UPDATE ato2024
SET err = err + 'CONTINENTAL_LEV不符合要求;'
WHERE (AUTH_TIREX LIKE '%马牌 / CONTINENTAL%' AND CONTINENTAL_LEV NOT IN ('一类店', '三类店', '二类店'))
OR (AUTH_TIREX NOT LIKE '%马牌 / CONTINENTAL%' AND CONTINENTAL_LEV <>'')
OR (CONTINENTAL_LEV IN ('一类店', '三类店', '二类店') AND AUTH_TIREX NOT LIKE '%马牌 / CONTINENTAL%');
---52. AUTH_TIREX和TOYO_LEV的联合验证
UPDATE ato2024
SET err = err + 'TOYO_LEV不符合要求;'
WHERE (AUTH_TIREX LIKE '%东洋 / TOYO%' AND TOYO_LEV NOT IN ('一类店', '二类店'))
OR (AUTH_TIREX NOT LIKE '%东洋 / TOYO%' AND TOYO_LEV <>'')
OR (TOYO_LEV IN ('一类店', '二类店') AND AUTH_TIREX NOT LIKE '%东洋 / TOYO%');
---53. AUTH_TIREX和NEN_LEV的联合验证
UPDATE ato2024
SET err = err + 'NEN_LEV不符合要求;'
WHERE (AUTH_TIREX LIKE '%耐克森 / NEXEN%' AND NEN_LEV NOT IN ('一类店', '二类店'))
OR (AUTH_TIREX NOT LIKE '%耐克森 / NEXEN%' AND NEN_LEV <>'')
OR (NEN_LEV IN ('一类店', '二类店') AND AUTH_TIREX NOT LIKE '%耐克森 / NEXEN%');
---54. AUTH_TIREX和CHAOYANG_LEV的联合验证
UPDATE ato2024
SET err = err + 'CHAOYANG_LEV不符合要求;'
WHERE (AUTH_TIREX LIKE '%中策（朝阳） / ZHONGCE（CHAOYANG）%' AND CHAOYANG_LEV NOT IN ('一类店', '三类店', '二类店'))
OR (AUTH_TIREX NOT LIKE '%中策（朝阳） / ZHONGCE（CHAOYANG）%' AND CHAOYANG_LEV <>'')
OR (CHAOYANG_LEV IN ('一类店', '三类店', '二类店') AND AUTH_TIREX NOT LIKE '%中策（朝阳） / ZHONGCE（CHAOYANG）%');
---55. AUTH_TIREX和GOODRIDE_LEV的联合验证
UPDATE ato2024
SET err = err + 'GOODRIDE_LEV不符合要求;'
WHERE (AUTH_TIREX LIKE '%中策（好运） / ZHONGCE（GOODRIDE）%' AND GOODRIDE_LEV NOT IN ('一类店', '三类店', '二类店'))
OR (AUTH_TIREX NOT LIKE '%中策（好运） / ZHONGCE（GOODRIDE）%' AND GOODRIDE_LEV <>'')
OR (GOODRIDE_LEV IN ('一类店', '三类店', '二类店') AND AUTH_TIREX NOT LIKE '%中策（好运） / ZHONGCE（GOODRIDE）%');
---56. AUTH_TIREX和WESTLAKE_LEV的联合验证
UPDATE ato2024
SET err = err + 'WESTLAKE_LEV不符合要求;'
WHERE (AUTH_TIREX LIKE '%中策（威狮） / ZHONGCE（WESTLAKE）%' AND WESTLAKE_LEV NOT IN ('一类店', '三类店', '二类店'))
OR (AUTH_TIREX NOT LIKE '%中策（威狮） / ZHONGCE（WESTLAKE）%' AND WESTLAKE_LEV <>'')
OR (WESTLAKE_LEV IN ('一类店', '三类店', '二类店') AND AUTH_TIREX NOT LIKE '%中策（威狮） / ZHONGCE（WESTLAKE）%');
---57. AUTH_TIREX和TRAZANO_LEV的联合验证
UPDATE ato2024
SET err = err + 'TRAZANO_LEV不符合要求;'
WHERE (AUTH_TIREX LIKE '%中策（全诺） / ZHONGCE（TRAZANO）%' AND TRAZANO_LEV NOT IN ('一类店', '三类店', '二类店'))
OR (AUTH_TIREX NOT LIKE '%中策（全诺） / ZHONGCE（TRAZANO）%' AND TRAZANO_LEV <>'')
OR (TRAZANO_LEV IN ('一类店', '三类店', '二类店') AND AUTH_TIREX NOT LIKE '%中策（全诺） / ZHONGCE（TRAZANO）%');
---58. USED_TIRE逻辑验证
UPDATE ato2024
SET err = err + 'USED_TIRE不符合要求;'
WHERE (STATUS = '否' AND USED_TIRE <>'')
OR (STATUS = '是' AND CATE_TIRENO = '0' AND USED_TIRE != '否')
OR (STATUS = '是' AND ISNUMERIC(CATE_TIRENO) = 1 AND 0+CATE_TIRENO > 0 AND USED_TIRE NOT IN ('否', '是'))
OR (STATUS = '是' AND CATE_TIRENO ='' AND USED_TIRE <>'');
---59. EM_LUB逻辑验证
UPDATE ato2024
SET err = err + 'EM_LUB不符合要求;'
WHERE (STATUS = '否' AND EM_LUB <>'')
OR (STATUS = '是' AND CATE_LUBNO = '0' AND EM_LUB != '否')
OR (STATUS = '是' AND ISNUMERIC(CATE_TIRENO) = 1 AND 0+CATE_LUBNO > 0 AND EM_LUB NOT IN ('否', '是'))
OR (STATUS = '是' AND CATE_LUBNO ='' AND EM_LUB <>'');
---60. LANDLINE逻辑验证
UPDATE ato2024
SET err = err + 'LANDLINE不符合要求;'
WHERE (STATUS = '否' AND LANDLINE <>'')
OR (STATUS = '是' AND (LEN(LANDLINE)>8 or LEN(LANDLINE)<7) AND LANDLINE <>'')
OR (LANDLINE <>'' AND LANDLINE IN (SELECT LANDLINE FROM ato2024 GROUP BY LANDLINE HAVING COUNT(*) > 1));
---60. 当 STATUS=是，LANDLINE 只能为空值或者7位数字或8位数字;LANDLINE 不能重复;
UPDATE ato2024
SET err = err + 'LANDLINE值错误;'
WHERE STATUS = '是'
AND (LANDLINE <>'' AND (LEN(LANDLINE) NOT IN (7, 8) OR ISNUMERIC(LANDLINE) = 0))
OR (LANDLINE IN (SELECT LANDLINE FROM ato2024 GROUP BY LANDLINE HAVING COUNT(*) > 1));
---61. 当 STATUS=是，CELLNO 只能为空值或者11位数字;CELLNO 不能重复;
UPDATE ato2024
SET err = err + 'CELLNO值错误;'
WHERE STATUS = '是'
AND (CELLNO <>'' AND (LEN(CELLNO) != 11 OR ISNUMERIC(CELLNO) = 0))
OR (CELLNO IN (SELECT CELLNO FROM ato2024 GROUP BY CELLNO HAVING COUNT(*) > 1));
---62. 当 STATUS=是，CHAIN 只能等于 '是' 或 '否';
UPDATE ato2024
SET err = err + 'CHAIN值错误;'
WHERE STATUS = '是' AND CHAIN NOT IN ('是', '否');
---63. 当 CHAIN=是，CHAIN 和 CHAINAME_OTHER 不能同时为空;
UPDATE ato2024
SET err = err + 'CHAINNAM和CHAINAME_OTHER不能同时为空;'
WHERE STATUS = '是' AND CHAIN = '是' AND CHAINNAM ='' AND CHAINAME_OTHER ='';
---64. 当 STATUS=是，OPENHR 只能等于特定的值;
UPDATE ato2024
SET err = err + 'OPENHR值错误;'
WHERE STATUS = '是'
AND OPENHR NOT IN ('2000年以前', '2010-2000年', '2011', '2012', '2013', '2014', '2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '不知道');
---65. 当 STATUS=是，ONL_SELLX 至少包含特定的值;
UPDATE ato2024
SET err = err + 'ONL_SELLX不符合要求;'
WHERE (STATUS = '否' AND ONL_SELLX <>'')
  OR (STATUS = '是' AND (
        ONL_SELLX =''
        OR NOT EXISTS (
            SELECT 1
            FROM (VALUES ('淘宝店'), ('天猫店'), ('京东店'), ('苏宁易购店'), ('国美店'),
                         ('拼多多'), ('微信公众号'), ('微信小程序'), ('微信群/朋友圈'),
                         ('抖音'), ('快手'), ('微博'),
                         ('汽车-途虎合作门店'), ('汽车-京东合作门店'), ('汽车-天猫合作门店'),
                         ('其它线上销售方式'), ('拒答'), ('以上销售方式都没有')
                 ) AS valid_options(op)
            WHERE ONL_SELLX LIKE '%' + op + '%'
        )
     )
  )
  OR (ONL_SELLX LIKE '%以上销售方式都没有%' AND ONL_SELLX <> '以上销售方式都没有;');  
---66. 当 STATUS=是，SUPPLYX 至少包含特定的值;
UPDATE ato2024
SET err = err + 'SUPPLYX不符合要求;'
WHERE (STATUS = '否' AND SUPPLYX <>'')  -- STATUS 为 '否' 时，SUPPLYX 应为空
  OR (STATUS = '是' AND (
        SUPPLYX =''  -- STATUS 为 '是' 时，SUPPLYX 不能为空
        OR NOT EXISTS (
            SELECT 1
            FROM (VALUES ('该店的主要进货渠道'), ('店铺拒答'), ('品牌APP直接下单'),
                         ('其他门店调货'), ('线上店商'), ('经销商'),
                         ('批发商'), ('其他')
                 ) AS valid_options(op)
            WHERE SUPPLYX LIKE '%' + op + '%'
        )
     )
  );
---67. 当 STATUS=是，WHS_PER 只能是小于等于50的数字;
UPDATE ato2024
SET err = err + 'WHS_PER值错误;'
WHERE STATUS = '是' AND (WHS_PER <>'' AND (WHS_PER > 50 OR ISNUMERIC(WHS_PER) = 0));
---68. 当 STATUS=是，ONL_PER 不为空;当 ONL_SELLX 等于 '以上销售方式都没有;'，ONL_PER 只能等于 0;
UPDATE ato2024
SET err = err + 'ONL_PER值错误;'
WHERE STATUS = '是'
AND (ONL_PER ='' OR (ONL_SELLX = '以上销售方式都没有;' AND ONL_PER != 0));
---69. 当 STATUS=是，AVER_LUBSELL 只能等于特定的值;
UPDATE ato2024
SET err = err + 'AVER_LUBSELL值错误;'
WHERE STATUS = '是'
AND CATE_LUBNO <>''
AND AVER_LUBSELL NOT IN ('<10升', '11-40升', '41-100升', '101-200升', '201-300升', '>301升');
---70. 当 STATUS=是，AVER_TIRESELL 只能等于特定的值;
UPDATE ato2024
SET err = err + 'AVER_TIRESELL值错误;'
WHERE STATUS = '是'
AND CATE_TIRENO <>''
AND AVER_TIRESELL NOT IN ('<10条', '11-20条', '21-50条', '51-100条', '101-200条', '>201条');
---71. 当 STATUS=是，LAT_TOV 只能等于特定的值;
UPDATE ato2024
SET err = err + 'LAT_TOV值错误;'
WHERE STATUS = '是'
AND LAT_TOV NOT IN ('5万以下', '5万-10万', '10万-20万', '20万-50万', '50万-80万', '80万-120万', '120万以上');
---72. CDAR_USER_ID_V1 不能为空;
UPDATE ato2024
SET err = err + 'CDAR_USER_ID_V1不能为空;'
WHERE CDAR_USER_ID_V1 ='';
---73. CREATED_BY_V1 不能为空;
UPDATE ato2024
SET err = err + 'CREATED_BY_V1不能为空;'
WHERE CREATED_BY_V1 ='';
---74. STARTIME 不能为空;
UPDATE ato2024
SET err = err + 'STARTIME不能为空;'
WHERE STARTIME ='';
---75. LEATIME 不能为空;
UPDATE ato2024
SET err = err + 'LEATIME不能为空;'
WHERE LEATIME ='';
---76. SUBMIT_TIME_V1 不能为空;
UPDATE ato2024
SET err = err + 'SUBMIT_TIME_V1不能为空;'
WHERE SUBMIT_TIME_V1 ='';
---77. STOREGA_1_1 不能为空;
UPDATE ato2024
SET err = err + 'STOREGA_1_1不能为空;'
WHERE STOREGA_1_1 ='' and STATUS='是';
---78. OTHERS_1_1 不能为空;
UPDATE ato2024
SET err = err + 'OTHERS_1_1不能为空;'
WHERE OTHERS_1_1 ='' and STATUS='是';
---79. OTHERS_1_2 不能为空;
UPDATE ato2024
SET err = err + 'OTHERS_1_2不能为空;'
WHERE OTHERS_1_2 ='' and STATUS='是';
---80. OTHERS_1_3 不能为空;
UPDATE ato2024
SET err = err + 'OTHERS_1_3不能为空;'
WHERE OTHERS_1_3 ='' and STATUS='是';
"""

# 调用函数并打印结果
results = extract_err_messages(text)
for result in results:
    print(result)