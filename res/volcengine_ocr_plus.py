import os
import pandas as pd

def recognize_single_image(visual_service, image_url):
    """
    识别单张图片链接
    :param visual_service: OCR 服务实例
    :param image_url: 图片链接
    :return: 识别结果
    """
    action = "OCRNormal"
    version = "2020-08-26"
    visual_service.set_api_info(action, version)

    form = {"image_url": image_url}
    resp = visual_service.ocr_api(action, form)

    # 处理返回结果
    if resp.get("code") == 10000:
        data = resp.get("data", {})
        if data:
            ocr_results = data.get("line_texts", [])
            print(f" 图片链接: {image_url} \n 识别结果: {ocr_results}\n")
            print("-" * 50)
            return {"success": True, "image_url": image_url, "results": ocr_results}
        else:
            return {"success": False, "image_url": image_url, "error": "没有识别到任何内容"}
    else:
        print(f" 图片链接: {image_url} \n 错误代码: {resp.get('code')}, 错误信息: {resp.get('message')}\n")
        print("-" * 50)
        return {
            "success": False,
            "image_url": image_url,
            "error": f"错误代码: {resp.get('code')}, 错误信息: {resp.get('message')}",
        }


def recognize_multiple_images(visual_service, file_path):
    """
    识别文本文件中的多个图片链接
    :param visual_service: OCR 服务实例
    :param file_path: 文本文件路径
    :return: 批量识别结果
    """
    if not os.path.exists(file_path):
        return {"success": False, "error": f"文本文件不存在: {file_path}"}

    results = []
    try:
        with open(file_path, "r") as f:
            image_urls = [line.strip() for line in f if line.strip()]
            for image_url in image_urls:
                result = recognize_single_image(visual_service, image_url)
                results.append(result)
    except Exception as e:
        return {"success": False, "error": f"处理文本文件时发生错误: {str(e)}"}

    return {"success": True, "results": results}


def main():
    from volcengine.visual.VisualService import VisualService

    # 初始化 OCR 服务
    visual_service = VisualService()
    ACCESS_KEY = ""
    SECRET_KEY = ""
    visual_service.set_ak(ACCESS_KEY)  # 替换为你的 Access Key
    visual_service.set_sk(SECRET_KEY)  # 替换为你的 Secret Key

    # 示例：识别单张图片链接
    # image_url = "https://youke1.picui.cn/s1/2025/07/21/687debc723a74.jpg"
    image_url = "https://youke1.picui.cn/s1/2025/08/04/68901ee586dfb.jpg"  # 替换为你的图片链接
    single_result = recognize_single_image(visual_service, image_url)
    if single_result["success"]:
        print(f"图片链接: {single_result['image_url']}")
        print(f"识别结果: {single_result['results']}")
    else:
        print(f"图片链接: {single_result['image_url']}")
        print(f"错误信息: {single_result['error']}")

    # 示例：识别文本文件中的多个图片链接
    # file_path = r"C:\Users\waju1001\Desktop\py\res\imageurl.txt"  # 替换为你的文本文件路径
    # batch_result = recognize_multiple_images(visual_service, file_path)
    # if batch_result["success"]:
    #     # 将结果写入excel文件
    #     results_df = pd.DataFrame(batch_result["results"])
    #     results_df.to_excel("ocr_results1.xlsx", index=False)
    #     print("批量识别结果已保存到 ocr_results.xlsx")
    #     # for result in batch_result["results"]:
    #     #     if result["success"]:
    #     #         print(f"图片链接: {result['image_url']}")
    #     #         print(f"识别结果: {result['results']}")
    #     #         print("-" * 50)
    #     #     else:
    #     #         print(f"图片链接: {result['image_url']}")
    #     #         print(f"错误信息: {result['error']}")
    #     #         print("-" * 50)
    #     print("批量识别完成")
    # else:
    #     print(f"错误信息: {batch_result['error']}")


if __name__ == "__main__":
    main()