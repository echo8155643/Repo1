import okhttp3.*;
import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;

public class JavaAIChat {
    public static void main(String[] args) throws Exception {
        // ⚠️ 临时填入你的 API Key，跑通后我们立刻改掉！
        String apiKey = System.getenv("DEEPSEEK_API_KEY");
        if (apiKey == null || apiKey.isEmpty()) {
            System.out.println("未读取到环境变量，请先设置或临时填写 Key");
            return;
        }

        OkHttpClient client = new OkHttpClient();

        // 构造 JSON 请求体
        String json = """
                {
                  "model": "deepseek-chat",
                  "messages": [
                    {"role": "user", "content": "你好，我是大二计算机学生，请用一句Java风格的话鼓励我！"}
                  ]
                }
                """;

        Request request = new Request.Builder()
                .url("https://api.deepseek.com/chat/completions")
                .header("Authorization", "Bearer " + apiKey)
                .header("Content-Type", "application/json")
                .post(RequestBody.create(json, MediaType.parse("application/json")))
                .build();

        System.out.println("Java 正在呼叫 DeepSeek...");

        try (Response response = client.newCall(request).execute()) {
            String responseBody = response.body().string();
            if (!response.isSuccessful()) {
                System.out.println("请求失败，状态码: " + response.code());
                System.out.println(responseBody);
                return;
            }

            // 解析返回的 JSON
            ObjectMapper mapper = new ObjectMapper();
            JsonNode root = mapper.readTree(responseBody);
            String aiReply = root.path("choices").get(0).path("message").path("content").asText();

            System.out.println("\n--- Java 收到的 AI 回复 ---");
            System.out.println(aiReply);
        }
    }
}