% Regenerate the 'cooling plate' column of Fig. 5b with MATLAB's default random stream.
% Runs in MATLAB and in GNU Octave (octave --no-gui --quiet replay.m).
if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed5489_state.txt'));   % MT19937 state of seed 5489
else
  rng('default');                                      % Mersenne Twister, seed 5489
end
u = rand(420, 1);
generated = 4.5 + u(281:420);                          % MATLAB indices: draws 280-419 (0-based)

T = dlmread('fig5b.csv', ',', 1, 0);                   % skip the header row; column 7 = cooling plate
published = T(:, 7);                                   % all 140 rows are filled
ok = sum(abs(round(generated * 1e5) / 1e5 - published) < 1e-9);
fprintf('%d of %d cells reproduced in MATLAB/Octave (cooling plate, 4.5 + u(281:420)).\n', ok, numel(published));
if ok ~= numel(published), exit(1); end
