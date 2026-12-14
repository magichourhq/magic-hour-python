from magic_hour.resources.v1.account import AccountClient, AsyncAccountClient
from magic_hour.resources.v1.ai_clothes_changer import (
    AiClothesChangerClient,
    AsyncAiClothesChangerClient,
)
from magic_hour.resources.v1.ai_face_editor import (
    AiFaceEditorClient,
    AsyncAiFaceEditorClient,
)
from magic_hour.resources.v1.ai_gif_generator import (
    AiGifGeneratorClient,
    AsyncAiGifGeneratorClient,
)
from magic_hour.resources.v1.ai_headshot_generator import (
    AiHeadshotGeneratorClient,
    AsyncAiHeadshotGeneratorClient,
)
from magic_hour.resources.v1.ai_image_editor import (
    AiImageEditorClient,
    AsyncAiImageEditorClient,
)
from magic_hour.resources.v1.ai_image_generator import (
    AiImageGeneratorClient,
    AsyncAiImageGeneratorClient,
)
from magic_hour.resources.v1.ai_image_upscaler import (
    AiImageUpscalerClient,
    AsyncAiImageUpscalerClient,
)
from magic_hour.resources.v1.ai_meme_generator import (
    AiMemeGeneratorClient,
    AsyncAiMemeGeneratorClient,
)
from magic_hour.resources.v1.ai_music_generator import (
    AiMusicGeneratorClient,
    AsyncAiMusicGeneratorClient,
)
from magic_hour.resources.v1.ai_qr_code_generator import (
    AiQrCodeGeneratorClient,
    AsyncAiQrCodeGeneratorClient,
)
from magic_hour.resources.v1.ai_talking_photo import (
    AiTalkingPhotoClient,
    AsyncAiTalkingPhotoClient,
)
from magic_hour.resources.v1.ai_ugc_ad import AiUgcAdClient, AsyncAiUgcAdClient
from magic_hour.resources.v1.ai_video_editor import (
    AiVideoEditorClient,
    AsyncAiVideoEditorClient,
)
from magic_hour.resources.v1.ai_video_translator import (
    AiVideoTranslatorClient,
    AsyncAiVideoTranslatorClient,
)
from magic_hour.resources.v1.ai_video_upscaler import (
    AiVideoUpscalerClient,
    AsyncAiVideoUpscalerClient,
)
from magic_hour.resources.v1.ai_voice_cloner import (
    AiVoiceClonerClient,
    AsyncAiVoiceClonerClient,
)
from magic_hour.resources.v1.ai_voice_generator import (
    AiVoiceGeneratorClient,
    AsyncAiVoiceGeneratorClient,
)
from magic_hour.resources.v1.animation import AnimationClient, AsyncAnimationClient
from magic_hour.resources.v1.audio_projects import (
    AsyncAudioProjectsClient,
    AudioProjectsClient,
)
from magic_hour.resources.v1.audio_to_video import (
    AsyncAudioToVideoClient,
    AudioToVideoClient,
)
from magic_hour.resources.v1.auto_subtitle_generator import (
    AsyncAutoSubtitleGeneratorClient,
    AutoSubtitleGeneratorClient,
)
from magic_hour.resources.v1.body_swap import AsyncBodySwapClient, BodySwapClient
from magic_hour.resources.v1.character_replace import (
    AsyncCharacterReplaceClient,
    CharacterReplaceClient,
)
from magic_hour.resources.v1.estimate import AsyncEstimateClient, EstimateClient
from magic_hour.resources.v1.face_detection import (
    AsyncFaceDetectionClient,
    FaceDetectionClient,
)
from magic_hour.resources.v1.face_swap import AsyncFaceSwapClient, FaceSwapClient
from magic_hour.resources.v1.face_swap_photo import (
    AsyncFaceSwapPhotoClient,
    FaceSwapPhotoClient,
)
from magic_hour.resources.v1.files import AsyncFilesClient, FilesClient
from magic_hour.resources.v1.head_swap import AsyncHeadSwapClient, HeadSwapClient
from magic_hour.resources.v1.image_background_remover import (
    AsyncImageBackgroundRemoverClient,
    ImageBackgroundRemoverClient,
)
from magic_hour.resources.v1.image_projects import (
    AsyncImageProjectsClient,
    ImageProjectsClient,
)
from magic_hour.resources.v1.image_to_video import (
    AsyncImageToVideoClient,
    ImageToVideoClient,
)
from magic_hour.resources.v1.lip_sync import AsyncLipSyncClient, LipSyncClient
from magic_hour.resources.v1.photo_colorizer import (
    AsyncPhotoColorizerClient,
    PhotoColorizerClient,
)
from magic_hour.resources.v1.saved_items import AsyncSavedItemsClient, SavedItemsClient
from magic_hour.resources.v1.text_to_video import (
    AsyncTextToVideoClient,
    TextToVideoClient,
)
from magic_hour.resources.v1.video_import import (
    AsyncVideoImportClient,
    VideoImportClient,
)
from magic_hour.resources.v1.video_projects import (
    AsyncVideoProjectsClient,
    VideoProjectsClient,
)
from magic_hour.resources.v1.video_to_video import (
    AsyncVideoToVideoClient,
    VideoToVideoClient,
)
from magic_hour.resources.v1.voices import AsyncVoicesClient, VoicesClient
from make_api_request import AsyncBaseClient, SyncBaseClient


class V1Client:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client
        self.image_projects = ImageProjectsClient(base_client=self._base_client)
        self.video_projects = VideoProjectsClient(base_client=self._base_client)
        self.face_detection = FaceDetectionClient(base_client=self._base_client)
        self.ai_clothes_changer = AiClothesChangerClient(base_client=self._base_client)
        self.ai_face_editor = AiFaceEditorClient(base_client=self._base_client)
        self.ai_gif_generator = AiGifGeneratorClient(base_client=self._base_client)
        self.ai_headshot_generator = AiHeadshotGeneratorClient(
            base_client=self._base_client
        )
        self.ai_image_editor = AiImageEditorClient(base_client=self._base_client)
        self.ai_image_generator = AiImageGeneratorClient(base_client=self._base_client)
        self.ai_image_upscaler = AiImageUpscalerClient(base_client=self._base_client)
        self.ai_meme_generator = AiMemeGeneratorClient(base_client=self._base_client)

        self.ai_qr_code_generator = AiQrCodeGeneratorClient(
            base_client=self._base_client
        )
        self.ai_talking_photo = AiTalkingPhotoClient(base_client=self._base_client)
        self.animation = AnimationClient(base_client=self._base_client)
        self.auto_subtitle_generator = AutoSubtitleGeneratorClient(
            base_client=self._base_client
        )
        self.face_swap = FaceSwapClient(base_client=self._base_client)
        self.face_swap_photo = FaceSwapPhotoClient(base_client=self._base_client)
        self.files = FilesClient(base_client=self._base_client)
        self.image_background_remover = ImageBackgroundRemoverClient(
            base_client=self._base_client
        )
        self.image_to_video = ImageToVideoClient(base_client=self._base_client)
        self.lip_sync = LipSyncClient(base_client=self._base_client)
        self.photo_colorizer = PhotoColorizerClient(base_client=self._base_client)
        self.text_to_video = TextToVideoClient(base_client=self._base_client)
        self.video_to_video = VideoToVideoClient(base_client=self._base_client)
        self.audio_projects = AudioProjectsClient(base_client=self._base_client)
        self.ai_voice_generator = AiVoiceGeneratorClient(base_client=self._base_client)
        self.ai_voice_cloner = AiVoiceClonerClient(base_client=self._base_client)
        self.head_swap = HeadSwapClient(base_client=self._base_client)
        self.body_swap = BodySwapClient(base_client=self._base_client)
        self.audio_to_video = AudioToVideoClient(base_client=self._base_client)
        self.ai_video_editor = AiVideoEditorClient(base_client=self._base_client)
        self.character_replace = CharacterReplaceClient(base_client=self._base_client)
        self.account = AccountClient(base_client=self._base_client)
        self.saved_items = SavedItemsClient(base_client=self._base_client)
        self.ai_video_translator = AiVideoTranslatorClient(
            base_client=self._base_client
        )
        self.ai_ugc_ad = AiUgcAdClient(base_client=self._base_client)
        self.ai_music_generator = AiMusicGeneratorClient(base_client=self._base_client)
        self.ai_video_upscaler = AiVideoUpscalerClient(base_client=self._base_client)
        self.voices = VoicesClient(base_client=self._base_client)
        self.estimate = EstimateClient(base_client=self._base_client)
        self.video_import = VideoImportClient(base_client=self._base_client)


class AsyncV1Client:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client
        self.image_projects = AsyncImageProjectsClient(base_client=self._base_client)
        self.video_projects = AsyncVideoProjectsClient(base_client=self._base_client)
        self.face_detection = AsyncFaceDetectionClient(base_client=self._base_client)
        self.ai_clothes_changer = AsyncAiClothesChangerClient(
            base_client=self._base_client
        )
        self.ai_face_editor = AsyncAiFaceEditorClient(base_client=self._base_client)
        self.ai_gif_generator = AsyncAiGifGeneratorClient(base_client=self._base_client)
        self.ai_headshot_generator = AsyncAiHeadshotGeneratorClient(
            base_client=self._base_client
        )
        self.ai_image_editor = AsyncAiImageEditorClient(base_client=self._base_client)
        self.ai_image_generator = AsyncAiImageGeneratorClient(
            base_client=self._base_client
        )
        self.ai_image_upscaler = AsyncAiImageUpscalerClient(
            base_client=self._base_client
        )
        self.ai_meme_generator = AsyncAiMemeGeneratorClient(
            base_client=self._base_client
        )

        self.ai_qr_code_generator = AsyncAiQrCodeGeneratorClient(
            base_client=self._base_client
        )
        self.ai_talking_photo = AsyncAiTalkingPhotoClient(base_client=self._base_client)
        self.animation = AsyncAnimationClient(base_client=self._base_client)
        self.auto_subtitle_generator = AsyncAutoSubtitleGeneratorClient(
            base_client=self._base_client
        )
        self.face_swap = AsyncFaceSwapClient(base_client=self._base_client)
        self.face_swap_photo = AsyncFaceSwapPhotoClient(base_client=self._base_client)
        self.files = AsyncFilesClient(base_client=self._base_client)
        self.image_background_remover = AsyncImageBackgroundRemoverClient(
            base_client=self._base_client
        )
        self.image_to_video = AsyncImageToVideoClient(base_client=self._base_client)
        self.lip_sync = AsyncLipSyncClient(base_client=self._base_client)
        self.photo_colorizer = AsyncPhotoColorizerClient(base_client=self._base_client)
        self.text_to_video = AsyncTextToVideoClient(base_client=self._base_client)
        self.video_to_video = AsyncVideoToVideoClient(base_client=self._base_client)
        self.audio_projects = AsyncAudioProjectsClient(base_client=self._base_client)
        self.ai_voice_generator = AsyncAiVoiceGeneratorClient(
            base_client=self._base_client
        )
        self.ai_voice_cloner = AsyncAiVoiceClonerClient(base_client=self._base_client)
        self.head_swap = AsyncHeadSwapClient(base_client=self._base_client)
        self.body_swap = AsyncBodySwapClient(base_client=self._base_client)
        self.audio_to_video = AsyncAudioToVideoClient(base_client=self._base_client)
        self.ai_video_editor = AsyncAiVideoEditorClient(base_client=self._base_client)
        self.character_replace = AsyncCharacterReplaceClient(
            base_client=self._base_client
        )
        self.account = AsyncAccountClient(base_client=self._base_client)
        self.saved_items = AsyncSavedItemsClient(base_client=self._base_client)
        self.ai_video_translator = AsyncAiVideoTranslatorClient(
            base_client=self._base_client
        )
        self.ai_ugc_ad = AsyncAiUgcAdClient(base_client=self._base_client)
        self.ai_music_generator = AsyncAiMusicGeneratorClient(
            base_client=self._base_client
        )
        self.ai_video_upscaler = AsyncAiVideoUpscalerClient(
            base_client=self._base_client
        )
        self.voices = AsyncVoicesClient(base_client=self._base_client)
        self.estimate = AsyncEstimateClient(base_client=self._base_client)
        self.video_import = AsyncVideoImportClient(base_client=self._base_client)
