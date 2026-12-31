# ==========================================
# 1. External libraries
# ==========================================

import tensorflow as tf
import keras.layers as KL
import keras.models as KM

from model import *
from model import resnet_unet_encoder 

#decoder place holder

def decoder_block(inputs, skip_features, num_filters):

    x = KL.Conv2DTranspose(num_filters, (2, 2), strides=2, padding='same')(inputs)

    skip_features = KL.Resizing(skip_features.shape[1],skip_features.shape[2])(x)

    x = KL.Concatenate()([x, skip_features])

    x = KL.Conv2D(num_filters, 3, padding='valid')(x)
    x = KL.Activation('relu')(x)
    x = KL.Conv2D(num_filters, 3, padding='valid')(x)
    x = KL.Activation('relu')(x)

    return x

class UNetModel():

    def __init__(self,num_classes,model_dir,config): 
        self.num_classes = num_classes
        self.model_dir = model_dir
        self.config = config

        # Build and store the actual Keras model
        self.keras_model = self.build(config)


    def build(self,config):   

        height, width = config.IMAGE_SHAPE[:2]
        
        # Image size must be dividable by 2 multiple times
        if h / 2**6 != int(h / 2**6) or w / 2**6 != int(w / 2**6):
            raise Exception("Image size must be dividable by 2 at least 6 times "
                            "to avoid fractions when downscaling and upscaling."
                            "For example, use 256, 320, 384, 448, 512, ... etc. ")

        input_image = KL.Input(shape=[height, width, 3], name="input_image")

        # setting the ecoding part

        C0 ,C1, C2, C3, C4, = resnet_unet_encoder(input_image, config.BACKBONE , train_bn=config.TRAIN_BN)
    
        d1 = decoder_block(C4, C3, 512)
        d2 = decoder_block(d1, C2, 256)
        d3 = decoder_block(d2, C0, 128)
        d4 = decoder_block(d3, None, 64)
        
        outputs = KL.Conv2D(self.num_classes, 1, padding='same', activation='sigmoid',name="segmentation_output")(d3)
        
        model = KM.Model(inputs=input_image, outputs=outputs,name="U-Net-ResNet")
        return model

u_net = UNetModel(1,r".\reports",config=config)
u_net.KM.summary()