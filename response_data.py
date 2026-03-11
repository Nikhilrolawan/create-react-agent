
# REST_response = {
#     "id": "v1_Chd2N0d2YWNpWUtJbWtxZmtQbjYyTXlROBIXdjdHdmFjaVlLSW1rcWZrUG42Mk15UTg",
#     "status": "completed",
#     "outputs": [
#         {
#             "signature": "CiRlMjQ4MzBhNy01Y2Q2LTQyZmUtOTk4Yi1lZTUzOWU3MmI5YzM=",
#             "type": "thought"
#         },
#         {
#             "text": "Hi there! How can I help you today?",
#             "type": "text"
#         }
#     ],
#     "usage": {
#         "total_tokens": 14,
#         "total_input_tokens": 4,
#         "input_tokens_by_modality": [
#             {
#                 "modality": "text",
#                 "tokens": 4
#             }
#         ],
#         "total_cached_tokens": 0,
#         "total_output_tokens": 10,
#         "total_tool_use_tokens": 0,
#         "total_thought_tokens": 0
#     },
#     "role": "model",
#     "created": "2026-03-10T05:53:05Z",
#     "updated": "2026-03-10T05:53:05Z",
#     "object": "interaction",
#     "model": "gemini-2.5-flash-lite"
# }


# Client_response = sdk_http_response=HttpResponse(
#   headers=<dict len=11>
# ) candidates=[Candidate(
#   content=Content(
#     parts=[
#       Part(
#         text='Hello! How can I help you today?'
#       ),
#     ],
#     role='model'
#   ),
#   finish_reason=<FinishReason.STOP: 'STOP'>,
#   index=0
# )] create_time=None model_version='gemini-2.5-flash-lite' prompt_feedback=None response_id='tZixaaKjCpjy4-EP0b7cmQQ' usage_metadata=GenerateContentResponseUsageMetadata(
#   candidates_token_count=9,
#   prompt_token_count=9,
#   prompt_tokens_details=[
#     ModalityTokenCount(
#       modality=<MediaModality.TEXT: 'TEXT'>,
#       token_count=9
#     ),
#   ],
#   total_token_count=18
# ) automatic_function_calling_history=[] parsed=None