# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name compression-codecs
%global full_version 0.4.39
%global pkgname compression-codecs-0.4

Name:           rust-compression-codecs-0.4
Version:        0.4.39
Release:        %autorelease
Summary:        Rust crate "compression-codecs"
License:        MIT OR Apache-2.0
URL:            https://github.com/Nullus157/async-compression
#!RemoteAsset:  sha256:2fe67f2944eef52fc7b106b8c9450d243a88701a0c065f7f57235e76abaed7df
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(compression-core-0.4/default) >= 0.4.33

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "compression-codecs"

%package     -n %{name}+all-algorithms
Summary:        Adaptors for various compression algorithms - feature "all-algorithms"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/brotli) = %{version}
Requires:       crate(%{pkgname}/bzip2) = %{version}
Requires:       crate(%{pkgname}/deflate) = %{version}
Requires:       crate(%{pkgname}/deflate64) = %{version}
Requires:       crate(%{pkgname}/gzip) = %{version}
Requires:       crate(%{pkgname}/lz4) = %{version}
Requires:       crate(%{pkgname}/lzma) = %{version}
Requires:       crate(%{pkgname}/xz) = %{version}
Requires:       crate(%{pkgname}/xz-parallel) = %{version}
Requires:       crate(%{pkgname}/zlib) = %{version}
Requires:       crate(%{pkgname}/zstd) = %{version}
Provides:       crate(%{pkgname}/all-algorithms) = %{version}

%description -n %{name}+all-algorithms
This metapackage enables feature "all-algorithms" for the Rust compression-codecs crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+brotli
Summary:        Adaptors for various compression algorithms - feature "brotli"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(brotli-8/default) >= 8.0.0
Provides:       crate(%{pkgname}/brotli) = %{version}

%description -n %{name}+brotli
This metapackage enables feature "brotli" for the Rust compression-codecs crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+bzip2
Summary:        Adaptors for various compression algorithms - feature "bzip2"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(bzip2-0.6/default) >= 0.6.1
Provides:       crate(%{pkgname}/bzip2) = %{version}

%description -n %{name}+bzip2
This metapackage enables feature "bzip2" for the Rust compression-codecs crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+deflate64
Summary:        Adaptors for various compression algorithms - feature "deflate64"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(deflate64-0.1/default) >= 0.1.10
Provides:       crate(%{pkgname}/deflate64) = %{version}

%description -n %{name}+deflate64
This metapackage enables feature "deflate64" for the Rust compression-codecs crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+flate2
Summary:        Adaptors for various compression algorithms - feature "flate2" and 2 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(flate2-1/default) >= 1.1.4
Provides:       crate(%{pkgname}/deflate) = %{version}
Provides:       crate(%{pkgname}/flate2) = %{version}
Provides:       crate(%{pkgname}/zlib) = %{version}

%description -n %{name}+flate2
This metapackage enables feature "flate2" for the Rust compression-codecs crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "deflate", and "zlib" features.

%package     -n %{name}+gzip
Summary:        Adaptors for various compression algorithms - feature "gzip"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/flate2) = %{version}
Requires:       crate(%{pkgname}/memchr) = %{version}
Provides:       crate(%{pkgname}/gzip) = %{version}

%description -n %{name}+gzip
This metapackage enables feature "gzip" for the Rust compression-codecs crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+libzstd
Summary:        Adaptors for various compression algorithms - feature "libzstd"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(zstd-0.13) >= 0.13.1
Provides:       crate(%{pkgname}/libzstd) = %{version}

%description -n %{name}+libzstd
This metapackage enables feature "libzstd" for the Rust compression-codecs crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+lz4
Summary:        Adaptors for various compression algorithms - feature "lz4"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(lz4-1/default) >= 1.28.1
Provides:       crate(%{pkgname}/lz4) = %{version}

%description -n %{name}+lz4
This metapackage enables feature "lz4" for the Rust compression-codecs crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+lzma
Summary:        Adaptors for various compression algorithms - feature "lzma" and 2 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(liblzma-0.4/default) >= 0.4.5
Provides:       crate(%{pkgname}/lzma) = %{version}
Provides:       crate(%{pkgname}/xz) = %{version}
Provides:       crate(%{pkgname}/xz2) = %{version}

%description -n %{name}+lzma
This metapackage enables feature "lzma" for the Rust compression-codecs crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "xz", and "xz2" features.

%package     -n %{name}+memchr
Summary:        Adaptors for various compression algorithms - feature "memchr"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(memchr-2/default) >= 2.0.0
Provides:       crate(%{pkgname}/memchr) = %{version}

%description -n %{name}+memchr
This metapackage enables feature "memchr" for the Rust compression-codecs crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+xz-parallel
Summary:        Adaptors for various compression algorithms - feature "xz-parallel"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/xz) = %{version}
Requires:       crate(liblzma-0.4/parallel) >= 0.4.5
Provides:       crate(%{pkgname}/xz-parallel) = %{version}

%description -n %{name}+xz-parallel
This metapackage enables feature "xz-parallel" for the Rust compression-codecs crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+zstd
Summary:        Adaptors for various compression algorithms - feature "zstd"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/libzstd) = %{version}
Requires:       crate(%{pkgname}/zstd-safe) = %{version}
Provides:       crate(%{pkgname}/zstd) = %{version}

%description -n %{name}+zstd
This metapackage enables feature "zstd" for the Rust compression-codecs crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+zstd-safe
Summary:        Adaptors for various compression algorithms - feature "zstd-safe"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(zstd-safe-7) >= 7.0.0
Provides:       crate(%{pkgname}/zstd-safe) = %{version}

%description -n %{name}+zstd-safe
This metapackage enables feature "zstd-safe" for the Rust compression-codecs crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+zstdmt
Summary:        Adaptors for various compression algorithms - feature "zstdmt"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/zstd) = %{version}
Requires:       crate(zstd-safe-7/zstdmt) >= 7.0.0
Provides:       crate(%{pkgname}/zstdmt) = %{version}

%description -n %{name}+zstdmt
This metapackage enables feature "zstdmt" for the Rust compression-codecs crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
