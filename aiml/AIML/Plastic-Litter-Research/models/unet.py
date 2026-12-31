import keras.layers as KL
import keras.models as KM
from detector import config


from model import *
from model import resnet_unet_encoder 

#decoder place holder

def decoder_block(inputs, skip_features, num_filters):

    # see in my notebook in the u-net decoder 
    # 1. we take the input freature map and upscale while incresasing the number of filtters
    x = KL.Conv2DTranspose(num_filters, kernel_size=2, strides=2, padding='same')(inputs)
    # 2. then we resize and align the upscaled fdreature map to same as skip feature size
    x = KL.Resizing(skip_features.shape[1],skip_features.shape[2])(x)
    # 3. then we combine both
    x = KL.Concatenate()([x, skip_features])
    # this whole above part is of the up conv 2x2

    x = KL.Conv2D(num_filters, 3, padding='valid')(x)
    x = KL.Activation('relu')(x)

    x = KL.Conv2D(num_filters, 3, padding='valid')(x)
    x = KL.Activation('relu')(x)

    return x


############################################################
#  U-Net Class
############################################################

class UNetModel():

    def __init__(self,num_classes,config): 
        self.num_classes = num_classes
        self.config = config

        # Build and store the actual Keras model
        self.keras_model = self.build()


    def build(self):   

        height, width = self.config.IMAGE_SHAPE[:2]
        
        # Image size must be dividable by 2 multiple times
        if height / 2**6 != int(height / 2**6) or width / 2**6 != int(width / 2**6):
            raise Exception("Image size must be dividable by 2 at least 6 times "
                            "to avoid fractions when downscaling and upscaling."
                            "For example, use 256, 320, 384, 448, 512, ... etc. ")

        input_image = KL.Input(shape=[height, width, 3], name="input_image")
        #input_image_meta = KL.Input(shape=[self.config.IMAGE_META_SIZE], name="input_image_meta")
        
        # setting the ecoding part

        C0 ,C1, C2, C3, C4, = resnet_unet_encoder( input_image, self.config.BACKBONE_Unet, train_bn=self.config.TRAIN_BN )
    
        d1 = decoder_block(C4, C3, 512)
        d2 = decoder_block(d1, C2, 256)
        d3 = decoder_block(d2, C1, 128)
        d4 = decoder_block(d3, C0, 64)
        
        outputs = KL.Conv2D(self.num_classes, 1, padding='same', activation='sigmoid',name="segmentation_output")(d4)
        # here we are the using that last right block of the model 
        
        model = KM.Model(inputs=input_image, outputs=outputs,name="U-Net-ResNet")
        return model

u_net = UNetModel(num_classes = 1,config=config)
u_net.keras_model.summary()

# To check the input and output dimensions:
print("Input shape:", u_net.keras_model.input_shape)
print("Output shape:", u_net.keras_model.output_shape)