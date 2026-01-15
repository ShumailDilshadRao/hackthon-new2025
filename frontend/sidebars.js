module.exports = {
  docs: [
    {
      type: 'category',
      label: 'Physical AI & Humanoid Robotics Textbook',
      items: [
        'intro',
        {
          type: 'category',
          label: 'Part I: Physical AI Foundations',
          items: [
            'physical-ai-foundations',
            {
              type: 'category',
              label: 'Embodied Intelligence',
              items: [
                'embodied-intelligence-principles',
                'sensorimotor-loops',
                'morphological-computation'
              ],
            },
            {
              type: 'category',
              label: 'Control Hierarchies',
              items: [
                'subsumption-architecture',
                'reactive-control',
                'deliberative-control'
              ],
            },
          ],
        },
        {
          type: 'category',
          label: 'Part II: ROS 2 Simulation and Control',
          items: [
            'ros2-fundamentals',
            'ros2-nodes-and-topics',
            'ros2-services-and-actions'
          ],
        },
        {
          type: 'category',
          label: 'Part III: Simulation-to-Real Transfer',
          items: [
            'simulation-transfer',
            'domain-randomization',
            'reality-gap'
          ],
        }
      ],
    },
  ],
};