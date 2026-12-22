# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name clatter
%global full_version 2.2.0
%global pkgname clatter-2

Name:           rust-clatter-2
Version:        2.2.0
Release:        %autorelease
Summary:        Rust crate "clatter"
License:        MIT
URL:            https://github.com/jmlepisto/clatter
#!RemoteAsset:  sha256:6fed49fa357a85c377c0f920e86100f5326111b09ad69f6de684e324e3ad8097
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(arrayvec-0.7/zeroize) >= 0.7.6
Requires:       crate(displaydoc-0.2) >= 0.2.5
Requires:       crate(rand-core-0.6/default) >= 0.6.0
Requires:       crate(thiserror-no-std-2) >= 2.0.2
Requires:       crate(zeroize-1/zeroize-derive) >= 1.8.1

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/alloc) = %{version}

%description
Source code for takopackized Rust crate "clatter"

%package     -n %{name}+aes-gcm
Summary:        No_std compatible implementation of Noise protocol framework with Post-Quantum extensions - feature "aes-gcm" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(aes-gcm-0.10/aes) >= 0.10.3
Provides:       crate(%{pkgname}/aes-gcm) = %{version}
Provides:       crate(%{pkgname}/use-aes-gcm) = %{version}

%description -n %{name}+aes-gcm
This metapackage enables feature "aes-gcm" for the Rust clatter crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "use-aes-gcm" feature.

%package     -n %{name}+blake2
Summary:        No_std compatible implementation of Noise protocol framework with Post-Quantum extensions - feature "blake2" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(blake2-0.10) >= 0.10.6
Provides:       crate(%{pkgname}/blake2) = %{version}
Provides:       crate(%{pkgname}/use-blake2) = %{version}

%description -n %{name}+blake2
This metapackage enables feature "blake2" for the Rust clatter crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "use-blake2" feature.

%package     -n %{name}+chacha20poly1305
Summary:        No_std compatible implementation of Noise protocol framework with Post-Quantum extensions - feature "chacha20poly1305" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(chacha20poly1305-0.10/rand-core) >= 0.10.1
Provides:       crate(%{pkgname}/chacha20poly1305) = %{version}
Provides:       crate(%{pkgname}/use-chacha20poly1305) = %{version}

%description -n %{name}+chacha20poly1305
This metapackage enables feature "chacha20poly1305" for the Rust clatter crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "use-chacha20poly1305" feature.

%package     -n %{name}+core
Summary:        No_std compatible implementation of Noise protocol framework with Post-Quantum extensions - feature "core"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/use-25519) = %{version}
Requires:       crate(%{pkgname}/use-aes-gcm) = %{version}
Requires:       crate(%{pkgname}/use-blake2) = %{version}
Requires:       crate(%{pkgname}/use-chacha20poly1305) = %{version}
Requires:       crate(%{pkgname}/use-rust-crypto-ml-kem) = %{version}
Requires:       crate(%{pkgname}/use-sha) = %{version}
Provides:       crate(%{pkgname}/core) = %{version}

%description -n %{name}+core
This metapackage enables feature "core" for the Rust clatter crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+default
Summary:        No_std compatible implementation of Noise protocol framework with Post-Quantum extensions - feature "default"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/std) = %{version}
Requires:       crate(%{pkgname}/use-25519) = %{version}
Requires:       crate(%{pkgname}/use-aes-gcm) = %{version}
Requires:       crate(%{pkgname}/use-blake2) = %{version}
Requires:       crate(%{pkgname}/use-chacha20poly1305) = %{version}
Requires:       crate(%{pkgname}/use-pqclean-ml-kem) = %{version}
Requires:       crate(%{pkgname}/use-rust-crypto-ml-kem) = %{version}
Requires:       crate(%{pkgname}/use-sha) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description -n %{name}+default
This metapackage enables feature "default" for the Rust clatter crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+getrandom
Summary:        No_std compatible implementation of Noise protocol framework with Post-Quantum extensions - feature "getrandom"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(getrandom-0.3/default) >= 0.3.3
Provides:       crate(%{pkgname}/getrandom) = %{version}

%description -n %{name}+getrandom
This metapackage enables feature "getrandom" for the Rust clatter crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+ml-kem
Summary:        No_std compatible implementation of Noise protocol framework with Post-Quantum extensions - feature "ml-kem" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(ml-kem-0.2/zeroize) >= 0.2.1
Provides:       crate(%{pkgname}/ml-kem) = %{version}
Provides:       crate(%{pkgname}/use-rust-crypto-ml-kem) = %{version}

%description -n %{name}+ml-kem
This metapackage enables feature "ml-kem" for the Rust clatter crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "use-rust-crypto-ml-kem" feature.

%package     -n %{name}+pqcrypto-mlkem
Summary:        No_std compatible implementation of Noise protocol framework with Post-Quantum extensions - feature "pqcrypto-mlkem"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(pqcrypto-mlkem-0.1) >= 0.1.1
Provides:       crate(%{pkgname}/pqcrypto-mlkem) = %{version}

%description -n %{name}+pqcrypto-mlkem
This metapackage enables feature "pqcrypto-mlkem" for the Rust clatter crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+pqcrypto-traits
Summary:        No_std compatible implementation of Noise protocol framework with Post-Quantum extensions - feature "pqcrypto-traits"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(pqcrypto-traits-0.3) >= 0.3.5
Provides:       crate(%{pkgname}/pqcrypto-traits) = %{version}

%description -n %{name}+pqcrypto-traits
This metapackage enables feature "pqcrypto-traits" for the Rust clatter crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha2
Summary:        No_std compatible implementation of Noise protocol framework with Post-Quantum extensions - feature "sha2" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(sha2-0.10) >= 0.10.9
Provides:       crate(%{pkgname}/sha2) = %{version}
Provides:       crate(%{pkgname}/use-sha) = %{version}

%description -n %{name}+sha2
This metapackage enables feature "sha2" for the Rust clatter crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "use-sha" feature.

%package     -n %{name}+std
Summary:        No_std compatible implementation of Noise protocol framework with Post-Quantum extensions - feature "std"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/alloc) = %{version}
Requires:       crate(%{pkgname}/getrandom) = %{version}
Requires:       crate(aes-gcm-0.10/aes) >= 0.10.3
Requires:       crate(aes-gcm-0.10/std) >= 0.10.3
Requires:       crate(blake2-0.10/std) >= 0.10.6
Requires:       crate(chacha20poly1305-0.10/rand-core) >= 0.10.1
Requires:       crate(chacha20poly1305-0.10/std) >= 0.10.1
Requires:       crate(ml-kem-0.2/std) >= 0.2.1
Requires:       crate(ml-kem-0.2/zeroize) >= 0.2.1
Requires:       crate(sha2-0.10/std) >= 0.10.9
Requires:       crate(zeroize-1/std) >= 1.8.1
Requires:       crate(zeroize-1/zeroize-derive) >= 1.8.1
Provides:       crate(%{pkgname}/std) = %{version}

%description -n %{name}+std
This metapackage enables feature "std" for the Rust clatter crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+use-pqclean-ml-kem
Summary:        No_std compatible implementation of Noise protocol framework with Post-Quantum extensions - feature "use-pqclean-ml-kem"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/getrandom) = %{version}
Requires:       crate(%{pkgname}/pqcrypto-mlkem) = %{version}
Requires:       crate(%{pkgname}/pqcrypto-traits) = %{version}
Provides:       crate(%{pkgname}/use-pqclean-ml-kem) = %{version}

%description -n %{name}+use-pqclean-ml-kem
This metapackage enables feature "use-pqclean-ml-kem" for the Rust clatter crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+x25519-dalek
Summary:        No_std compatible implementation of Noise protocol framework with Post-Quantum extensions - feature "x25519-dalek" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(x25519-dalek-2/static-secrets) >= 2.0.1
Requires:       crate(x25519-dalek-2/zeroize) >= 2.0.1
Provides:       crate(%{pkgname}/use-25519) = %{version}
Provides:       crate(%{pkgname}/x25519-dalek) = %{version}

%description -n %{name}+x25519-dalek
This metapackage enables feature "x25519-dalek" for the Rust clatter crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "use-25519" feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
