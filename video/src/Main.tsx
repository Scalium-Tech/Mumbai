import React from 'react';
import {
    AbsoluteFill,
    Audio,
    interpolate,
    staticFile,
    useCurrentFrame,
    useVideoConfig,
} from 'remotion';
import lyricsData from './lyrics.json';

export const Main: React.FC = () => {
    const frame = useCurrentFrame();
    const { fps } = useVideoConfig();
    const currentTime = frame / fps;

    // Find the current active lyric line
    const activeLyric = lyricsData.find(
        (l) => currentTime >= l.start && currentTime <= l.end
    );

    return (
        <AbsoluteFill
            style={{
                backgroundColor: 'black',
                color: 'white',
                justifyContent: 'center',
                alignItems: 'center',
                display: 'flex',
                fontSize: 80,
                fontFamily: 'Outfit, sans-serif',
                padding: '0 100px',
                textAlign: 'center',
            }}
        >
            <Audio src={staticFile('audio.mp3')} />

            {activeLyric ? (
                <div
                    key={activeLyric.start}
                    style={{
                        opacity: interpolate(
                            currentTime,
                            [
                                activeLyric.start,
                                activeLyric.start + 0.2,
                                activeLyric.end - 0.2,
                                activeLyric.end,
                            ],
                            [0, 1, 1, 0],
                            { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' }
                        ),
                        transform: `scale(${interpolate(
                            currentTime,
                            [activeLyric.start, activeLyric.end],
                            [1, 1.1]
                        )})`,
                        lineHeight: 1.2,
                        fontWeight: 'bold',
                        textShadow: '0 0 20px rgba(255,255,255,0.3)',
                    }}
                >
                    {activeLyric.text}
                </div>
            ) : null}
        </AbsoluteFill>
    );
};
