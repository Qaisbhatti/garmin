import json
import json5
import requests
from pexecute.thread import ThreadLoom

def divide_list(lst, n):

    sublist_length = len(lst) // n

    num_larger_sublists = len(lst) % n

    start = 0
    end = sublist_length

    sublists = []

    for i in range(n):
        if i < num_larger_sublists:
            end += 1

        sublists.append(lst[start:end])
        start = end
        end += sublist_length

    return sublists

def fetch_raw_data(urls):

    for url in urls:

        cookies = {
            '_pk_id.69.d223': '65cd954bcb4db958.1761907796.',
            '_fbp': 'fb.1.1761907795960.272191230620684471',
            '_gcl_au': '1.1.792184301.1761907797',
            '_pin_unauth': 'dWlkPVpESXhORGhqWldJdFpHSXdaaTAwTURrd0xUazVaamt0TVRjeE9UTmpNekJsTmpReQ',
            '_pk_id.69.d223': '65cd954bcb4db958.1761907796.',
            '_hjSessionUser_748865': 'eyJpZCI6ImJmZWFmMjhlLWY2ZTEtNWYxYS1iNzM3LWQxZTdmZDUwMDczNyIsImNyZWF0ZWQiOjE3NjE5MDc3OTU5OTEsImV4aXN0aW5nIjp0cnVlfQ==',
            'checkout_continuity_service': '34f2ac14-5077-48a1-b07f-bcef51b80bd4',
            '_gid': 'GA1.2.1108314226.1762170190',
            '__utmz': '143254506.1762170190.1.1.utmcsr=(direct)|utmccn=(direct)|utmcmd=(none)',
            '_pk_id.1.d223': '2486c053198d9ee5.1762248938.',
            '_ga_1K2WNZ9N3T': 'GS2.1.s1762248938$o1$g0$t1762250126$j60$l0$h0',
            '_hjSessionUser_1939392': 'eyJpZCI6ImNlMjFkNzVhLWJlNGMtNTE2YS1iMGIxLWM0NDM3MTIxMTU4ZiIsImNyZWF0ZWQiOjE3NjIxNzAwOTUyNzYsImV4aXN0aW5nIjp0cnVlfQ==',
            '_cfuvid': '7Zn5Xbl5kN9ALDaXWtuVZJWNeZRQIU26zpubAQndzso-1762333936372-0.0.1.1-604800000',
            'GarminBuyCacheKey': 'none',
            '__cflb': '02DiuHacrHERLg1MhX9L9bHrmNGGsNbxttbyaDqfyEhcp',
            'CONSENTMGR': 'consent:true%7Cts:1762334890534',
            '_ga': 'GA1.1.1996421420.1761907796',
            '__utma': '143254506.1996421420.1761907796.1762170190.1762334892.2',
            '__utmc': '143254506',
            'ADRUM': 's=1762334933109&r=https%3A%2F%2Ffly.garmin.com%2Ffly-garmin%2Fdevices%2Foverview%3F0',
            '_hjSession_748865': 'eyJpZCI6ImJiZmFhNzg3LWMyZjctNDcwOS04MGJiLTNmOGEwOWE5YmQzMSIsImMiOjE3NjIzMzk3MDk2NDYsInMiOjAsInIiOjAsInNiIjowLCJzciI6MCwic2UiOjAsImZzIjowLCJzcCI6MH0=',
            '_pk_ses.69.d223': '1',
            'cf_clearance': 'wXqylWnClrPYCiltD97IzxVZnoKJtrV5tDGJJCGk0_Q-1762341025-1.2.1.1-DmdW4exGEDrPZ0ylbJp3quRc6UNkH1UMqip8HLbeYZ94ovao4Gm_BfASsTvDL5DmgTzqARk5sz9jn4.OkWgp9AQZB6EwFiWD17VlbidFH9YSn8r.XClOHnUZ.NPMMma21639oJTxVgjKmwBC2W4ifgktD_EtJpwelVTZPwNBLuoB4pvWN5aFCq1MSPm9lec46DKEhi_gNKW36MpUvBId6gkbvzpascPF52o9NGcCWBs',
            'notice_behavior': 'none',
            'cto_bundle': 'z6o79l9vb1FKTVEzUTQ4QVRsTTJ1UWpSTm5ZQ053c2F4MTlMdm9YVklpJTJGaEEzTzNFM055UmZYeSUyQkd2TmpFeSUyQkJ2bE53eWtnOGtHcldXdnBzQllKNUNhaTA3RkpUbSUyQjJ2ZmdKVWhtejJvV1ZvWktCNjclMkZnNndUUVlqaUNXSXZmSjJSakdWVjFCdHU1T3hxdm1mMGM5M2paUVRRJTNEJTNE',
            '_uetsid': '286b9570b89511f08a4f67a2f43a54ba|1452mi7|2|g0r|0|2133',
            '__cf_bm': 'eA.IZaRuAI8Jl6u7tp.9SB478EGDS_jxr_nUW0LbQtE-1762342237-1.0.1.1-UMR_kJs0NiSWVeROcMsc1_AbZfg7LTRESwz121jHvCQ.tszl1rlXbpD52Wk9o3..UJ1TGnTlWS9D.idy7_VxWhHD5yQf7yt47hZRXF8sfLs',
            '_uetvid': '56a42520b64711f082745f459883705f|w8kx8l|1762342263086|46|1|bat.bing.com/p/insights/c/a',
            'utag_main': '_sn:2$_ss:0%3Bexp-session$ses_id:1762168110320%3Bexp-session$_pn:81%3Bexp-session$_se:1582%3Bexp-session$_st:1762344209671%3Bexp-session',
            '_ga_DHVMQZ6WGH': 'GS2.1.s1762339709$o10$g1$t1762342409$j60$l0$h0',
        }

        headers = {
            'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
            'accept-language': 'en-US,en;q=0.9',
            'priority': 'u=0, i',
            'sec-ch-ua': '"Google Chrome";v="141", "Not?A_Brand";v="8", "Chromium";v="141"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-platform': '"Windows"',
            'sec-fetch-dest': 'document',
            'sec-fetch-mode': 'navigate',
            'sec-fetch-site': 'none',
            'sec-fetch-user': '?1',
            'upgrade-insecure-requests': '1',
            'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36',
            # 'cookie': '_pk_id.69.d223=65cd954bcb4db958.1761907796.; _fbp=fb.1.1761907795960.272191230620684471; _gcl_au=1.1.792184301.1761907797; _pin_unauth=dWlkPVpESXhORGhqWldJdFpHSXdaaTAwTURrd0xUazVaamt0TVRjeE9UTmpNekJsTmpReQ; _pk_id.69.d223=65cd954bcb4db958.1761907796.; _hjSessionUser_748865=eyJpZCI6ImJmZWFmMjhlLWY2ZTEtNWYxYS1iNzM3LWQxZTdmZDUwMDczNyIsImNyZWF0ZWQiOjE3NjE5MDc3OTU5OTEsImV4aXN0aW5nIjp0cnVlfQ==; checkout_continuity_service=34f2ac14-5077-48a1-b07f-bcef51b80bd4; _gid=GA1.2.1108314226.1762170190; __utmz=143254506.1762170190.1.1.utmcsr=(direct)|utmccn=(direct)|utmcmd=(none); _pk_id.1.d223=2486c053198d9ee5.1762248938.; _ga_1K2WNZ9N3T=GS2.1.s1762248938$o1$g0$t1762250126$j60$l0$h0; _hjSessionUser_1939392=eyJpZCI6ImNlMjFkNzVhLWJlNGMtNTE2YS1iMGIxLWM0NDM3MTIxMTU4ZiIsImNyZWF0ZWQiOjE3NjIxNzAwOTUyNzYsImV4aXN0aW5nIjp0cnVlfQ==; _cfuvid=7Zn5Xbl5kN9ALDaXWtuVZJWNeZRQIU26zpubAQndzso-1762333936372-0.0.1.1-604800000; GarminBuyCacheKey=none; __cflb=02DiuHacrHERLg1MhX9L9bHrmNGGsNbxttbyaDqfyEhcp; CONSENTMGR=consent:true%7Cts:1762334890534; _ga=GA1.1.1996421420.1761907796; __utma=143254506.1996421420.1761907796.1762170190.1762334892.2; __utmc=143254506; ADRUM=s=1762334933109&r=https%3A%2F%2Ffly.garmin.com%2Ffly-garmin%2Fdevices%2Foverview%3F0; _hjSession_748865=eyJpZCI6ImJiZmFhNzg3LWMyZjctNDcwOS04MGJiLTNmOGEwOWE5YmQzMSIsImMiOjE3NjIzMzk3MDk2NDYsInMiOjAsInIiOjAsInNiIjowLCJzciI6MCwic2UiOjAsImZzIjowLCJzcCI6MH0=; _pk_ses.69.d223=1; cf_clearance=wXqylWnClrPYCiltD97IzxVZnoKJtrV5tDGJJCGk0_Q-1762341025-1.2.1.1-DmdW4exGEDrPZ0ylbJp3quRc6UNkH1UMqip8HLbeYZ94ovao4Gm_BfASsTvDL5DmgTzqARk5sz9jn4.OkWgp9AQZB6EwFiWD17VlbidFH9YSn8r.XClOHnUZ.NPMMma21639oJTxVgjKmwBC2W4ifgktD_EtJpwelVTZPwNBLuoB4pvWN5aFCq1MSPm9lec46DKEhi_gNKW36MpUvBId6gkbvzpascPF52o9NGcCWBs; notice_behavior=none; cto_bundle=z6o79l9vb1FKTVEzUTQ4QVRsTTJ1UWpSTm5ZQ053c2F4MTlMdm9YVklpJTJGaEEzTzNFM055UmZYeSUyQkd2TmpFeSUyQkJ2bE53eWtnOGtHcldXdnBzQllKNUNhaTA3RkpUbSUyQjJ2ZmdKVWhtejJvV1ZvWktCNjclMkZnNndUUVlqaUNXSXZmSjJSakdWVjFCdHU1T3hxdm1mMGM5M2paUVRRJTNEJTNE; _uetsid=286b9570b89511f08a4f67a2f43a54ba|1452mi7|2|g0r|0|2133; __cf_bm=eA.IZaRuAI8Jl6u7tp.9SB478EGDS_jxr_nUW0LbQtE-1762342237-1.0.1.1-UMR_kJs0NiSWVeROcMsc1_AbZfg7LTRESwz121jHvCQ.tszl1rlXbpD52Wk9o3..UJ1TGnTlWS9D.idy7_VxWhHD5yQf7yt47hZRXF8sfLs; _uetvid=56a42520b64711f082745f459883705f|w8kx8l|1762342263086|46|1|bat.bing.com/p/insights/c/a; utag_main=_sn:2$_ss:0%3Bexp-session$ses_id:1762168110320%3Bexp-session$_pn:81%3Bexp-session$_se:1582%3Bexp-session$_st:1762344209671%3Bexp-session; _ga_DHVMQZ6WGH=GS2.1.s1762339709$o10$g1$t1762342409$j60$l0$h0',
        }

        try:
            response = requests.get(url, cookies=cookies, headers=headers, timeout=600)
            print(response, url)
            content = response.text
            start_index = content.find('var GarminAppBootstrap =')
            if start_index == -1:
                raise ValueError("GarminAppBootstrap not found")

            # find the first '{' after the variable name
            start_brace = content.find('{', start_index)
            if start_brace == -1:
                raise ValueError("Opening brace not found")

            # ab balanced braces count karke poora object nikalte hain
            brace_count = 0
            end_index = start_brace
            for i in range(start_brace, len(content)):
                if content[i] == '{':
                    brace_count += 1
                elif content[i] == '}':
                    brace_count -= 1
                    if brace_count == 0:
                        end_index = i
                        break

            json_text = content[start_brace:end_index + 1]
            json_text = json_text.replace('\n', '').replace('\r', '')
            data = json5.loads(json_text)
            keys = list(data["skus"].keys())
            
            for key in keys:
                if len(data['skus'][key]['images']['gallery']) > 1:
                    images_list = []
                    try:
                        productId = data['skus'][key]['productId']
                    except:
                        productId = ""
                    try:
                        title = data['skus'][key]['seo']['title']
                    except:
                        title = ""
                    try:
                        price = data['skus'][key]['price']['price']['price']
                    except:
                        price = ""
                    try:
                        productName = data['skus'][key]['productName']
                    except:
                        productName = ""
                    try:
                        productVariation = data['skus'][key]['productVariation']
                    except:
                        productVariation = ""
                    try:
                        pvName = data['skus'][key]['pvName']
                    except:
                        pvName = ""
                    try:
                        partNumber = data['skus'][key]['partNumber']
                    except:
                        partNumber = ""
                    try:
                        producturl = "https://www.garmin.com"+data['skus'][key]['url']
                    except:
                        producturl = ""
                    try:
                        shippingDisclaimer = data['skus'][key]['shippingDisclaimer'].replace('&ndash;', "-")
                    except:
                        shippingDisclaimer = ""
                    try:
                        image_1 = data['skus'][key]['images']['defaultImage']['image']
                        images_list.append(image_1)
                    except:
                        pass
                    try:
                        image_all = data['skus'][key]['images']['gallery']
                        for images in image_all:
                            images_list.append(images['image'])
                    except:
                        pass
                    try:
                        productHeaderDetails = data['skus'][key]['productHeaderDetails']
                    except:
                        productHeaderDetails = ""
                    try:
                        softwareLink = data['skus'][key]['sidebar']['quickLinks']['softwareLink']
                    except:
                        softwareLink = ""
                    try:
                        Overview = data['skus'][key]['tabs']['overviewTab']['content']
                    except:
                        Overview = ""
                    try:
                        in_the_box = data['skus'][key]['tabs']['inTheBoxTab']['content']
                    except:
                        in_the_box = ""
                    try:
                        Accessories = data['skus'][key]['tabs']['accessoriesTab']['content']
                    except:
                        Accessories = ""
                    try:
                        Specs = data['skus'][key]['tabs']['specsTab']['content']
                    except:
                        Specs = ""
                    try:
                        in_stock = data['skus'][key]['inStock']
                    except:
                        in_stock = ""
                    try:
                        sellable = data['skus'][key]['sellable']
                    except:
                        sellable = ""
                    
                    bread_lst = []
                    try:
                        breadCrumbs = data['breadCrumbs']
                        for breads in breadCrumbs:
                            breadcrumb_name = breads['categoryName']
                            bread_lst.append(breadcrumb_name)
                    except:
                        pass
                    
                    breadcrumb = " > ".join(bread_lst)

                    garmin_data = {
                        "product_url":producturl,
                        "breadcrumb": breadcrumb,
                        "title": title,
                        "price": price,
                        "product_id": productId,
                        "product_name": productName,
                        "product_variation": productVariation,
                        "pv_name": pvName,
                        "part_number": partNumber,
                        "shipping_disclaimer": shippingDisclaimer,
                        "images": images_list,
                        "product_header_details": productHeaderDetails,
                        "software_link": softwareLink,
                        "overview": Overview,
                        "in_the_box": in_the_box,
                        "accessories": Accessories,
                        "space": Specs,
                        "in_stock": in_stock,
                        "sellable": sellable,
                    }
                    all_data.append(garmin_data)

                    with open("garmin_data_sample_1.json", 'w', encoding='utf-8') as j:
                        json.dump(all_data, j, indent=4, ensure_ascii=False)
        except Exception as e:
            print(e)

if __name__ == "__main__":

    all_data = []
    with open("garmin_urls_unique.json", 'r', encoding='utf-8') as j:
        product_urls = json.loads(j.read())
    # for url in product_urls:
    #     fetch_raw_data(url)

    number_of_threads = 5
    sub_lists = divide_list(product_urls, number_of_threads)
    loom = ThreadLoom(max_runner_cap=number_of_threads)

    for idx, urls in enumerate(sub_lists):
        loom.add_function(fetch_raw_data, [urls])

    loom.execute()

